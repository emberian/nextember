# Beyond $\mathcal{I}$-Confluence: Multi-Locus Shared Objects, Verifiable Partial Views, Capability-Chain Rollups, and Zero-Stall Proof-Carrying Upgrades

**Scope:** Blueprint-grade PL, distributed-systems, and cryptographic synthesis across [`obend`](file:///Users/ember/dev/obend), [`breadstuffs` (`dregg`)](file:///Users/ember/dev/breadstuffs), [`minidregg`](file:///Users/ember/dev/minidregg), and [`leanuweave`](file:///Users/ember/dev/leanuweave), grounded in 20 newly archived primary papers in [`~/paperbin/`](file:///Users/ember/paperbin/) alongside the existing post-quantum folding, lookup, and lens literature on disk.

---

## 0. Executive Diagnosis: Genuine Intellectual Overlap vs. Where `obend`, `dregg`, and `leanuweave` Stopped Short

Across [`breadstuffs`](file:///Users/ember/dev/breadstuffs), [`minidregg`](file:///Users/ember/dev/minidregg), [`leanuweave`](file:///Users/ember/dev/leanuweave), and [`obend`](file:///Users/ember/dev/obend), the underlying architectural north star is **not** a join-semilattice CRDT library and **not** a single-sequencer BFT state machine. Read together from source, all four repositories are converging toward a **capability-confined, multi-locus, proof-carrying persistent object substrate** in which:

1. **Logical objects** (open-recursive `Core4` / C4 prototypes in [Spec/C4.lean](file:///Users/ember/dev/obend/lean/Obend/Spec/C4.lean#L130-L144), cells/pages in [Vault/Store.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Store.lean) and [DREGG-DOCUMENT-FOUNDATION.md](file:///Users/ember/dev/breadstuffs/docs/DREGG-DOCUMENT-FOUNDATION.md#L14-L25)) live simultaneously across offline edge devices, browser/GUI surfaces, confined sandboxes ([Polis/HouyhnhnmMonitor.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/HouyhnhnmMonitor.lean#L1-L130)), and BFT/custody clusters.
2. **Collaborators hold attenuated partial views** (`Frustum.project` and `Frustum.snip` in [Vault/FrustumMembrane.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/FrustumMembrane.lean#L308-L368), `NExpr.peval` residual membranes in [Vault/Form.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Form.lean#L51-L80), `MembraneEnvelope` in [MEMBRANE-MERGE-SEAM.md](file:///Users/ember/dev/breadstuffs/docs/deos/MEMBRANE-MERGE-SEAM.md#L46-L62)), mutating local drafts offline without ambient authority or full-world visibility.
3. **Authority is carried as offline-attenuable, revocable capability chains** ([Polis/ZkBiscuit.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/ZkBiscuit.lean#L378-L582), [Polis/CapTP.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/CapTP.lean#L259-L369), [dregg-auth/src/credential/chain.rs](file:///Users/ember/dev/breadstuffs/dregg-auth/src/credential/chain.rs#L326-L530)).
4. **Long-lived worlds evolve their laws, schemas, and representations in flight** ([Slot/SupportSheaf.lean](file:///Users/ember/dev/obend/lean/Obend/Slot/SupportSheaf.lean#L114-L176), [Repair/AlgConfig.lean](file:///Users/ember/dev/obend/lean/Obend/Repair/AlgConfig.lean#L191-L263), [Repair/CoalgConfig.lean](file:///Users/ember/dev/obend/lean/Obend/Repair/CoalgConfig.lean#L370-L505), [Repair/DeltaLensRenew.lean](file:///Users/ember/dev/obend/lean/Obend/Repair/DeltaLensRenew.lean#L42-L115), [Judge/Genealogy.lean](file:///Users/ember/dev/obend/lean/Obend/Judge/Genealogy.lean#L248-L356)).

### Why Earlier Iterations Shrunk the Target Mechanism

When earlier model lanes lacked the exact PL, distributed-systems, and cryptographic papers below, they repeatedly collapsed continuous design spaces into brittle dichotomies or unproved executor checks:

| Architectural Problem | What `breadstuffs` (`dregg`) & `leanuweave` Built | What `obend` Built (`HEAD = 43ebd791`) | Exact Gap Against the 3-Steps-Ahead Bar |
| :--- | :--- | :--- | :--- |
| **1. Multi-Locus Mutation of Non-Commutative Objects** | `breadstuffs` [turn.rs](file:///Users/ember/dev/breadstuffs/turn/src/turn.rs#L800-L818) restricts `Turn::is_coordination` to self-cell `EmitEvent`s with zero state/balance delta; `stitch_pair` ([BRANCH-AND-STITCH-PROTOCOL.md](file:///Users/ember/dev/breadstuffs/docs/deos/BRANCH-AND-STITCH-PROTOCOL.md#L56-L79)) lossy-drops non-monotone branch ops at a centralized settlement gate. `leanuweave` ([Confluence.lean](file:///Users/ember/dev/leanuweave/docs/MAP.md#L73), [Ancestral.lean](file:///Users/ember/dev/leanuweave/docs/MAP.md#L103), [UNDONE.md](file:///Users/ember/dev/leanuweave/docs/UNDONE.md#L60-L83)) classifies bare semilattice joins and 1-step LCA, leaving distributed op-log/criss-cross engines open (`U-0064`, `U-0148`). | [Vault/Branch.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Branch.lean#L611-L674) (`confluentLaw`) auto-merges only **3 scalar `Nat` combinators** (`add`, `max`, `union`). All other concurrent edits either replay left-then-right at the tip (**non-commutative**: swapping sides alters `Refusal.stale` outcomes, `#L84-L87`) or stall as passive `Conflict.writes` records (`obend branch resolve`). Moreover (`#L80-L82`), a branch's own write made *before* its own revocation fails at settlement. | Missing **Semidirect-Product RDTs** ($C_{\text{data}} \rtimes_\triangleright C_{\text{ctrl}}$ where ACL/schema/structural ops transform concurrent data ops rather than conflicting), **GSP prefix-consistent speculation** (`known · pending` rebase + delta reduction), **RedBlue generator/shadow splitting**, **CISE token/escrow modular proof rules**, and **MixT/Gallifrey IFC consistency typing**. |
| **2. Verifiable Partial Views Over Terabyte State** | `breadstuffs` [DERIVED-CELLS.md](file:///Users/ember/dev/breadstuffs/docs/deos/DERIVED-CELLS.md#L79-L86) (`verify_derivation`) requires the verifier to download **all** source cells in cleartext and explicitly lacks an in-circuit witness (`#L145-L164`). | [Vault/Form.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Form.lean#L51-L80) (`NExpr.peval`) & [FrustumMembrane.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/FrustumMembrane.lean#L405-L476) prove *honest-host* non-interference; [Projection.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Projection.lean#L506-L534) proves static Merkle multiproofs; [WorldTree.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/WorldTree.lean#L41-L49) hardcodes `totalSlots = 4096`; [Lsafe.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Lsafe.lean#L50-L53) ships whole witness slices under a symmetric MAC. | Zero mechanism for a client holding only $V = \pi_M(S)$ ($|V| \ll |S|$) to **cryptographically verify** that an untrusted cluster's view transition $V \to V'$ was faithfully computed by object code $C$ over hidden state $S \setminus V$ without downloading $S$ or leaking $S \setminus V$. Needs **$\lambda^\bullet$ (`gpads`) authenticated shallow-projection streams** compiled into **SuperNeo / ProtogaLattice pay-per-bit small-field PCD**. |
| **3. Sublinear Capability Chains & Revocation** | `breadstuffs` [chain.rs](file:///Users/ember/dev/breadstuffs/dregg-auth/src/credential/chain.rs#L474-L530) (`verify_hybrid`) walks all $k$ blocks in $O(k)$ (~5.3 KB/hop for ML-DSA-65 pubkey + sig), exposes every intermediate holder key and caveat in cleartext, and has no native revocation accumulator. [FOLDING-RECURSION-PRIMER.md](file:///Users/ember/dev/breadstuffs/docs/deos/FOLDING-RECURSION-PRIMER.md#L74-L100) halted on PQ + BabyBear field mismatch. | [Polis/ZkBiscuit.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/ZkBiscuit.lean#L6-L9) states outright: *"Nothing here is a proof system: there is no zero knowledge and no succinct argument in this module."* `foldChain` (`#L572-L576`) takes $O(k \log |R|)$ over cleartext `Array Block` + full in-memory `RevokedSet`, exposes deterministic `acc.lineage`, and **breaks across revocation epochs** without re-walking all $k$ cleartext hops. | Needs **Epoch-Decoupled Lattice-Folded Capability Rollups**: offline $O(1)$ PCD hop folding (**SuperNeo** / **ProtogaLattice**, solving *both* PQ and 64-bit small-field native arithmetic!) paired with a **blinded hop-nullifier polynomial commitment** checked at presentation time in $O(1)$ verifier work against an **Indexed Sorted-Gap Verkle/Ajtai `RevokedRoot_e`** via **LogUp\***. |
| **4. Orthogonal Persistence & In-Flight Upgrade** | `breadstuffs` [UPGRADEABLE-VK-REGISTRY.md](file:///Users/ember/dev/breadstuffs/docs/deos/UPGRADEABLE-VK-REGISTRY.md#L58-L78) swaps verifier keys behind an `onlyOwner`/timelock pointer with zero state-representation transform or cross-version message translation. | [Vault/Replay.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Replay.lean#L82-L83) explicitly punts: *"Out of scope: migration-time relinking (replaying a log under a changed step)."* [AlgConfig.lean](file:///Users/ember/dev/obend/lean/Obend/Repair/AlgConfig.lean#L180-L188) requires total bijections (`AlgEquiv`); [Genealogy.lean](file:///Users/ember/dev/obend/lean/Obend/Judge/Genealogy.lean#L73-L94) fixes a single `H.State`. | Real upgrades add/split/tighten fields while offline replicas still run older versions. Needs **Upstart `pastSO`/`futureSO` simulation objects** + **Thor ownership-encapsulated lazy per-bucket transforms** + **Symmetric Complemented Edit Lenses** ($\partial V_n \leftrightarrows_C \partial V_{n+1}$) + **Realizability `QuotAssembly` & `Genealogy` proof transport**. |

---

## 1. Pillar I: Multi-Locus Shared Objects Beyond Naive $\mathcal{I}$-Confluence

### 1.1 Why Naive $\mathcal{I}$-Confluence Is Too Weak for Real Objects

Bailis et al.'s $\mathcal{I}$-confluence ([bailis2014-coordination-avoidance-database-systems.pdf](file:///Users/ember/paperbin/bailis2014-coordination-avoidance-database-systems.pdf), [arXiv:1402.2237](https://arxiv.org/abs/1402.2237)) and its mechanization in `leanuweave` ([Confluence.lean](file:///Users/ember/dev/leanuweave/docs/MAP.md#L73)) model replicas as bare join-semilattices $(S, \sqcup)$ and ask whether $I(x) \wedge I(y) \implies I(x \sqcup y)$. In that flat state-join picture, *almost every interesting object operation fails*:
- **Permissions $\times$ Edits:** Admin $A$ revokes or narrows $B$'s capability (`revoke(B)` / `epoch++`) concurrently with $B$ editing field `f` or admin $C$ granting a sub-capability;
- **Algebraic / Structural Transforms $\times$ Point Mutations:** Initializing/deleting a sub-collection or applying a map-wide transform (`homap`, `renameField`, `mult(k)`) concurrently with inserting an item (`apply(k, add(v))`);
- **Tree / Graph Moves:** Moving subtrees concurrently (`move(x, p1)` $\parallel$ `move(p1, x)`), where union creates a cycle;
- **Numeric / Capacity Floors:** Escrowed budgets, seat caps, and conditional invariants (`balance >= floor`), where raw PN-counter joins overdraw;
- **Read-Modify-Write Local Responsiveness:** Offline edge clients executing multi-step sequential methods that must observe their own unconfirmed writes immediately (*Read-My-Writes*) without blocking on WAN BFT.

### 1.2 Frontier Excavation & Comparative Matrix

The PL and distributed-systems literature solved each piece of this puzzle through **six distinct mathematical mechanisms**—which have never yet been unified into one proof-carrying substrate:

| Paper (Archived in `~/paperbin/` + Public Link) | Core Mathematical Abstraction | What Non-Commutative Class It Solves | Residual Limitation Alone |
| :--- | :--- | :--- | :--- |
| **Burckhardt, Fähndrich, Leijen, Wood (ECOOP '12)** — *Cloud Types for Eventual Consistency* ([pdf](file:///Users/ember/paperbin/burckhardt2012-cloud-types-eventual-consistency.pdf), [txt](file:///Users/ember/paperbin/burckhardt2012-cloud-types-eventual-consistency.txt), [DOI](https://doi.org/10.1007/978-3-642-31057-7_14)) | **Fork-Join Automata & Revision Diagrams**: Cloud entities, total `CArray` maps, relative `CInt.add`, `yield` / `flush`. | Eliminates read/write lost-update anomalies on structured records/tables; local fork executes offline with zero blocking. | Hub-and-spoke whole-state sync; no fine-grained capability guards or Byzantine fault tolerance. |
| **Burckhardt, Gotsman, Yang, Zawirski (POPL '14)** — *Replicated Data Types: Specification, Verification, Optimality* ([pdf](file:///Users/ember/paperbin/burckhardt2014-replicated-data-types-spec-verif-optimality.pdf), [txt](file:///Users/ember/paperbin/burckhardt2014-replicated-data-types-spec-verif-optimality.txt), [DOI](https://doi.org/10.1145/2535838.2535848)) | **Visibility + Arbitration Event Graphs** $(E, \text{op}, \text{vis}, \text{ar})$ & **Replication-Aware Simulations** + space-optimality lower bounds. | Declaratively specifies arbitrary conflict-resolution semantics as functions of event contexts $(E, \text{vis}, \text{ar})$, decoupling local replica verification from global network reasoning. | Proves single-RDT implementations optimal, but does not synthesize cross-object invariant preservation. |
| **Burckhardt, Leijen, Protzenko, Fähndrich (ECOOP '15)** — *Global Sequence Protocol (GSP)* ([pdf](file:///Users/ember/paperbin/burckhardt2015-global-sequence-protocol-gsp.pdf), [txt](file:///Users/ember/paperbin/burckhardt2015-global-sequence-protocol-gsp.txt), [DOI](https://doi.org/10.4230/LIPIcs.ECOOP.2015.999)) | **Prefix-Consistent Speculative Rebase**: Client state is `compositelog := known · pending · txbuf`, paired with algebraic **Update Sequence Reduction** into compact State/Delta objects + on-demand `flush()`. | Gives **every** sequential state machine offline Read-My-Writes, atomic multi-key update batches, read stability (`pull`), and exact linearizability on `flush()`, with $O(|\Delta|)$ reduced deltas! | Assumes a trusted crash-fault server for RTOB; unreduced non-commuting `pending` ops replay linearly on top of newly arrived `known` prefixes without invariant refusal/compensation. |
| **Li, Porto, Clement, Gehrke, Preguiça, Rodrigues (OSDI '12)** — *RedBlue Consistency* ([pdf](file:///Users/ember/paperbin/li2012-redblue-consistency-fast-when-possible-osdi12.pdf), [txt](file:///Users/ember/paperbin/li2012-redblue-consistency-fast-when-possible-osdi12.txt)) & **Gotsman, Yang, Ferreira, Najafzadeh, Shapiro (POPL '16)** — *CISE* ([pdf](file:///Users/ember/paperbin/gotsman2016-cise-reasoning-consistency-choices-popl16.pdf), [txt](file:///Users/ember/paperbin/gotsman2016-cise-reasoning-consistency-choices-popl16.txt), [DOI](https://doi.org/10.1145/2837614.2837625)) | **Generator / Shadow Splitting** (`u(S) -> shadow_u`) + **Symmetric Token Conflict Relations** $(\text{Token}, \bowtie)$ with modular rely-guarantee proof obligations (automated in SMT; extended to reactive dataflows in **LoRe**, [arXiv:2304.07133](https://arxiv.org/abs/2304.07133), [pdf](file:///Users/ember/paperbin/koehler-salvaneschi2023-lore-verifiably-safe-local-first-2304.07133.pdf)). | Splits non-commutative operations (e.g. `accrueInterest`: generator reads $S$, emits commutative `add(0.05*S)` shadow!) and replaces global BFT locks with **fine-grained conflict tokens / escrows** ($\tau_1 \bowtie \tau_2$) only between mutually incompatible shadows. | Shadow ops still assume pairwise commutativity outside $\bowtie$; no algebraic action for non-commuting control $\times$ data ops without acquiring a conflict token. |
| **Milano & Myers (PLDI '18)** — *MixT* ([pdf](file:///Users/ember/paperbin/milano-myers2018-mixt-mixing-consistency-geodistributed-pldi18.pdf), [txt](file:///Users/ember/paperbin/milano-myers2018-mixt-mixing-consistency-geodistributed-pldi18.txt), [DOI](https://doi.org/10.1145/3192366.3192375)), **Milano et al. (SNAPL '19)** — *Gallifrey* ([pdf](file:///Users/ember/paperbin/milano2019-tour-of-gallifrey-snapl19.pdf), [txt](file:///Users/ember/paperbin/milano2019-tour-of-gallifrey-snapl19.txt), [DOI](https://doi.org/10.4230/LIPIcs.SNAPL.2019.11)), & **Lewchenko et al. (ICFP '19)** — *Carol* ([DOI](https://doi.org/10.1145/3341710)) | **Consistency-as-Integrity IFC Lattice** ($\ell_{\text{eventual}} \sqsubseteq \ell_{\text{causal}} \sqsubseteq \ell_{\text{serializable}}$) + **Orthogonal Interface Restrictions** (`shared[R] T`), **Monotonic Tests**, **Explicit Branches**, and **Contingency Callbacks**. | Compile-time IFC prevents weakly consistent reads from tainting strongly consistent decisions (closing MixT's dual-winner bug!) and statically splits mixed transactions across consistency tiers; Gallifrey swaps `Restriction`s dynamically at epoch boundaries. | Gallifrey's merge clauses are author-written per restriction; lacks machine-checked proof certificates on wire messages. |
| **Weidner, Miller, Meiklejohn (ICFP/PaPoC '20)** — *Semidirect Products of Op-Based CRDTs* ([pdf](file:///Users/ember/paperbin/weidner2020-composing-decomposing-crdts-semidirect-products-2004.04303.pdf), [txt](file:///Users/ember/paperbin/weidner2020-composing-decomposing-crdts-semidirect-products-2004.04303.txt), [arXiv:2004.04303](https://arxiv.org/abs/2004.04303)), **Kaki et al. (OOPSLA '19)** / **Soundarapandian et al. (PLDI '22)** — *Certified MRDTs* ([pdf](file:///Users/ember/paperbin/kaki2019-mergeable-replicated-data-types-oopsla19.pdf), [pdf](file:///Users/ember/paperbin/soundarapandian2022-certified-mergeable-replicated-data-types-2203.14518.pdf), [arXiv:2203.14518](https://arxiv.org/abs/2203.14518)), **Laddad et al. (OOPSLA '22)** — *Katara* ([pdf](file:///Users/ember/paperbin/laddad2022-katara-synthesizing-crdts-verified-lifting-2205.12425.pdf), [arXiv:2205.12425](https://arxiv.org/abs/2205.12425)), & **Kuessner et al. (ECOOP '23)** — *ARDTs* ([pdf](file:///Users/ember/paperbin/kuessner2023-algebraic-replicated-data-types-secure-local-first-ecoop23.pdf), [DOI](https://doi.org/10.4230/LIPIcs.ECOOP.2023.8)) | **Semidirect Product $C_1 \rtimes_\triangleright C_2$**: Given partial action $\triangleright : M_2 \times M_1 \rightharpoonup M_1$ satisfying `m₂ · (m₁ · σ) = (m₂ ▷ m₁) · (m₂ · σ)` and `m₂ ▷ (m₂' ▷ m₁) = m₂' ▷ (m₂ ▷ m₁)`, concurrent $M_1, M_2$ converge **with zero coordination** even when causal $\prec$ and arbitration order form cycles! Paired with **Fugue** tree-origins ([pdf](file:///Users/ember/paperbin/weidner-kleppmann2023-fugue-minimizing-interleaving.pdf)), **Mimram–Di Giusto** pushouts ([pdf](file:///Users/ember/paperbin/mimram-digiusto2013-categorical-theory-of-patches.pdf)), and **MRDT invertible relational $(\alpha, \gamma)$ lifting**. | Handles `add` $\rtimes$ `mult`, `Map.apply` $\rtimes$ `homap`, `Seq` $\rtimes$ `reverse`/`rangeRemove`, `DataOp` $\rtimes$ `ACLEpochFilter`, and synthesizes 3-way LCA merges from sequential specs (`Quark`/`Katara`) with coordination-free AEAD (`ARDTs`). | Semidirect history $H \subseteq M_2 \times \mathcal{T}$ grows without causal-stability/GSP prefix compaction; cannot alone prevent resource overdraft without CISE/Escrow tokens. |

*(Note also separation-logic footprint framing via Wickerson, Dodds, and Parkinson's **Ribbon Proofs** (ESOP '13): disjoint state slices flow past concurrent steps as independent horizontal ribbons—the exact graphical algebra underlying `Obend.Slot.SupportSheaf`'s `disjoint_transport_sound` and `Obend.Vault.Hyperedge`'s `vaultTurn_disjoint_commutes`.)*

---

### 1.3 Three-Steps-Ahead Design I: **Stratified Semidirect GSP Objects (`SS-GSP`)**

Instead of `obend`'s current binary fallback (`confluentLaw` over 3 `Nat` ops vs. non-commutative tip replay in [Vault/Branch.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Branch.lean#L611-L674)), we equip every `Core4` shared object with a **4-stratum algebraic execution & reconciliation engine** that strictly subsumes CRDTs, MRDTs, GSP, CISE, and MixT:

```mermaid
flowchart TD
    Client["Local Edge / Sandbox Replica r"] -->|"1. Generator on composite view"| Shadow["Typed Shadow Effect m + Consistency Grade l"]
    Shadow -->|"l = Blue (Zero-Coord)"| SD["Semidirect Action Engine: C_data ⋊_▷ C_ctrl"]
    Shadow -->|"l = Amber (Bounded Token)"| Token["Local Escrow / Lease Capability Slice (CISE τ ⋈ τ')"]
    Shadow -->|"l = Red (Global Barrier)"| GSP["GSP Flush / Simplex Quorum Cert"]
    SD --> Composite["GSP Composite State: confirmedPrefix · (C_ctrl ▷ pendingQueue)"]
    Token --> Composite
    GSP -->|"RTOB / Blocklace Finality"| Anchor["Confirmed Prefix Compaction (Drops causal-stable H_ctrl)"]
    Anchor -->|"Rebase pending via ▷"| Composite
```

#### Mechanism Breakdown & Mathematical Laws

1. **Consistency-Typed Generator/Shadow Splitting (MixT + RedBlue inside `Core4`)**:
   - Extend `Core.Ty` with a two-axis grade `(q : Quantity, c : Consistency)` drawn from the integrity lattice $\mathcal{L}_C$:
     $$\mathsf{Blue}_{\text{pure}} \sqsubset \mathsf{Blue}_{\rtimes} \sqsubset \mathsf{Amber}_{\text{token}(\tau)} \sqsubset \mathsf{Red}_{\text{quorum}}$$
     ordered **contravariantly as integrity** ($\mathsf{Red} \le_{\text{integrity}} \mathsf{Blue}$, i.e., $\mathsf{Blue}$ data cannot flow into a $\mathsf{Red}$ guard without an explicit `endorseViaFlush` or `monotonicTest` witness, preventing MixT's dual-winner anomaly at compile time!).
   - Every object method $f(s, \text{args})$ elaborates into a **read-only Generator** evaluated against the replica's local composite state $S_{\text{local}} = \text{eval}(\text{known} \cdot \text{pending})$ and a **typed Shadow Effect** $m$ tagged with its minimal required grade in $\mathcal{L}_C$.

2. **Iterated Semidirect Product $C_{\text{data}} \rtimes_{\triangleright_1} C_{\text{struct}} \rtimes_{\triangleright_2} C_{\text{acl}}$ (Solving Permissions $\times$ Structural Edits $\times$ Data Without Coordination!)**:
   - Decompose an object's `Blue` shadow space into a tower of op-based modules $M_1 \rtimes_{\triangleright} M_2$:
     - **$M_1$ (Content / Numeric / Sequence Ops):** Fugue tree-origin text/list inserts ([Uwueave/Fugue.lean](file:///Users/ember/dev/leanuweave/docs/MAP.md#L120)), additive deltas, map key updates, Pijul atom-graph patches ([Doc/Merge.lean](file:///Users/ember/dev/obend/lean/Obend/Doc/Merge.lean#L112-L199)).
     - **$M_2$ (Structural & Policy Operators Acting on $M_1$ via $\triangleright$):**
       1. *Higher-order container & schema operators*: `homap(g) ▷ put(k, v) = put(k, g(v))`, `scale(a) ▷ add(d) = add(a * d)`.
       2. *Authoritative capability & ACL operators*: Let $m_2 = \mathsf{revoke}(\text{nul}, t_{\text{vc}}) \in M_2$ and $m_1 = \mathsf{signedOp}(\text{capProof}, \delta, t'_{\text{vc}}) \in M_1$. Define the partial action $\triangleright$:
          $$\mathsf{revoke}(\text{nul}, t) \triangleright \mathsf{signedOp}(\pi, \delta, t') = \begin{cases} \mathsf{noop} & \text{if } \text{nul} \in \pi.\text{nullifiers} \wedge \neg(t' \prec_{\text{causal}} t) \\ \mathsf{signedOp}(\pi, \delta, t') & \text{otherwise} \end{cases}$$
          Look at what that single equation fixes in `Obend/Vault/Branch.lean`!
          - In `Branch.lean:80-82`, a branch's own write made *causally before* ($t' \prec t$) its own later revocation was wrongly killed at settlement because authority was checked flatly at the tip! Under $\triangleright$, if $t' \prec_{\text{causal}} t$ (verified by hash-DAG ancestry in the signed receipt!), $\neg(t' \prec t)$ is **false**, so the causally prior authorized write **survives**, whereas any **concurrent or causally later** write ($t' \parallel t$ or $t \prec t'$) is deterministically annihilated to $\mathsf{noop}$ at *every* replica!
          - Moreover, two concurrent revocations $\mathsf{revoke}(\text{nul}_1, t_1)$ and $\mathsf{revoke}(\text{nul}_2, t_2)$ trivially satisfy Weidner's **(action commutes)** law $m_2 \triangleright (m_2' \triangleright m_1) = m_2' \triangleright (m_2 \triangleright m_1)$ because conjunction of survival guards is commutative and idempotent!

3. **CISE Escrowed Capability Slices (`Amber` Tier — Sub-Consensus Invariant Preservation)**:
   - For accumulation invariants (`balance >= floor`, `seats <= cap`), `leanuweave` proved `budget_defeats_every_faithful_merge` ([Ancestral.lean](file:///Users/ember/dev/leanuweave/docs/MAP.md#L103)). Rather than escalating every spend to global `Simplex` (`Red`), we fuse `Obend.Vault.Mandate` (`delegate_conserves` in [UnifiedDeos.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/UnifiedDeos.lean#L456-L458)) with **CISE token conflict relations**:
     - Each replica $r$ holds an **Escrow Lease Capability** $\mathsf{Lease}(r, \text{asset}, q_r, \text{exp})$ granting local `Amber` spend authority up to $q_r$ (`escrow_local_bound_iconfluent`).
     - Local spends `spend(r, amt)` with $\text{amt} \le q_r - \text{spent}_r$ carry token $\tau_r$ where $\tau_r \not\bowtie \tau_{r'}$ for $r \neq r'$—so replicas mutate the **same logical account balance** offline with **zero cross-replica messages**, and only `rebalanceEscrow` carries $\tau_{\text{global}} \bowtie \tau_r$.

4. **GSP Confirmed-Prefix Compaction + Rebase (Killing Semidirect Metadata Bloat)**:
   - Weidner et al.'s raw $C_1 \rtimes_\triangleright C_2$ keeps $H \subseteq M_2 \times \mathcal{T}$ until causal stability. By running $C_1 \rtimes_\triangleright C_2$ **inside Burckhardt's GSP state split** `(confirmedState : Σ, pending : List (M₁ ⊕ M₂), contingencies : Map RoundId Callback)`:
     - While offline, local reads see $\text{eval}(\text{confirmedState} \text{ acted on by } \text{pending})$—instant Read-My-Writes!
     - When `Simplex` / `Blocklace` finalizes a new round $r_{\text{remote}}$ into `confirmedState`, the client rebases its local `pending` queue in $O(|\text{pending}|)$ using $\triangleright$ (for `Blue` ops) or checks CISE/precondition guards (firing Gallifrey `contingent` callbacks if a provisional `Red` branch lost a race), and **immediately garbage-collects all finalized $M_2$ tombstones** below the confirmed watermark!

#### Concrete Lean 4 Kernel Carrier for `Obend/Vault/SemidirectGsp.lean`

```lean
/-- Verified Semidirect Action Law (Weidner–Miller–Meiklejohn 2020 + Causal Guard) -/
structure SemidirectRDT (Σ M₁ M₂ : Type) where
  apply₁ : M₁ → Σ → Option Σ
  apply₂ : M₂ → Σ → Option Σ
  act    : M₂ → M₁ → Option M₁
  comm₁  : ∀ {a b : M₁} {σ σa σb : Σ},
    apply₁ a σ = some σa → apply₁ b σ = some σb →
    ∃ σ', apply₁ b σa = some σ' ∧ apply₁ a σb = some σ'
  comm₂  : ∀ {u v : M₂} {σ σu σv : Σ},
    apply₂ u σ = some σu → apply₂ v σ = some σv →
    ∃ σ', apply₂ v σu = some σ' ∧ apply₂ u σv = some σ'
  reord  : ∀ {m₁ : M₁} {m₂ : M₂} {σ σ₁ σ₂ : Σ},
    apply₁ m₁ σ = some σ₁ → apply₂ m₂ σ = some σ₂ →
    ∃ m₁' σ', act m₂ m₁ = some m₁' ∧ apply₂ m₂ σ₁ = some σ' ∧ apply₁ m₁' σ₂ = some σ'
  act_comm : ∀ (u v : M₂) (m : M₁),
    (act v m).bind (act u) = (act u m).bind (act v)

/-- GSP Replica State with Semidirect Pending Rebase & Zero-Bloat Confirmed Compaction -/
structure GspReplica (Σ M₁ M₂ : Type) where
  confirmedRoot : Digest256
  confirmed     : Σ
  pending       : List (M₁ ⊕ M₂)
```

- **Falsifiable `#tooth`:** Mutate `reord` or drop `act m₂` during `onReceiveRemote (.inr m₂)` so `pending` replays `m₁` untransformed; the convergence theorem `gsp_semidirect_quiescent_agreement` must turn red in the Lean kernel on the 2-replica `mult(2); add(1)` $\parallel$ `mult(3); add(4)` diamond!

---

## 2. Pillar II: Verifiable Partial Views Over Terabyte-Scale Shared Objects

### 2.1 The Core Problem: Capabilities Hide State, So How Do You Verify Remote View Deltas?

Suppose a shared `WorldTree` object $S$ (a multi-organization ledger, knowledge graph, or simulation state) is **10 TB** across $2^{30}$ cells, anchored on-chain or in `Simplex` by a single 32-byte commitment $R_t = \mathsf{Commit}(S_t)$.
A client (say a mobile node or a sandboxed agent) holds a capability membrane $M$ whose reachable frustum $V_t = \pi_M(S_t)$ is **12 KB** (20 cells).
Now a remote cluster executes a canonical `.obend` multi-party turn $T$ that touches **both** hidden cells $H_t \subseteq S_t \setminus V_t$ (e.g., counterparties' private order books, hidden links, or upstream source cells of a derived aggregate) **and** projected cells in $V_t$, advancing the global root $R_t \to R_{t+1}$ and handing the client a new 12 KB view $V_{t+1}$ (or delta $\Delta V$).

Look at why **neither** `obend` **nor** `breadstuffs` solves this today:
1. **`Obend/Vault/Projection.lean` (`BlindedMultiProof`)** proves *static inclusion*: that $V_{t+1}$ equals $\pi_M(S_{t+1})$ for *some* state committed in $R_{t+1}$. It proves **zero** about whether the *transition* $S_t \xrightarrow{T} S_{t+1}$ obeyed the canonical object code $C$ on hidden cells $S_t \setminus V_t$!
2. **`Obend/Vault/Form.lean` (`NExpr.peval`)** lets an owner pre-specialize a single affine law into a residual `Form` *if the owner is trusted*. If the remote cluster is untrusted, a lying cluster can partially evaluate against **fabricated** hidden fields $H'_t \neq H_t$ and hand the client a bogus residual `Form` or bogus `DerivedCell` sum!
3. **`breadstuffs` `cell/src/derived.rs` (`verify_derivation`)** forces the client to download *every* source cell in $H_t$, violating both **sublinear bandwidth** ($O(|S|)$ instead of $O(|\Delta V|)$) and **confidentiality** (leaking $S_t \setminus V_t$)!

### 2.2 The Exact Theoretical Bridge: $\lambda^\bullet$ (`gpads`) $\times$ `NExpr.peval` $\times$ `SuperNeo` / `ProtogaLattice` PCD

Three papers in [`~/paperbin/`](file:///Users/ember/paperbin/) snap together to solve this completely:

1. **Andrew Miller, Michael Hicks, Jonathan Katz, Elaine Shi (POPL '14)** — *Authenticated Data Structures, Generically* ($\lambda^\bullet$, [pdf](file:///Users/ember/paperbin/miller2014-authenticated-data-structures-generically-popl14.pdf), [txt](file:///Users/ember/paperbin/miller2014-authenticated-data-structures-generically-popl14.txt), [DOI](https://doi.org/10.1145/2535838.2535851)):
   - Introduces type constructor $\bullet \tau$ with `auth : τ → •τ` and `unauth : •τ → τ`.
   - At the **Prover**, $\bullet \tau$ is stored as $\langle h, v \rangle$ where $h = H(\lfloor v \rfloor)$ is the hash of the *shallow projection* $\lfloor v \rfloor$ (replacing every nested $\bullet \tau'$ child with its 32-byte digest). Calling `unauth ⟨h, v⟩` appends $\lfloor v \rfloor$ to a **proof stream** $\pi$.
   - At the **Verifier**, $\bullet \tau$ is **just the 32-byte digest $h$**! Calling `unauth h` pops $s$ from $\pi$, checks $H(s) = h$, and continues executing the *exact same typed program* in time and space $O(|\pi|) = O(\text{touched paths})$, never touching unvisited subtrees of a terabyte structure!
   - **What $\lambda^\bullet$ alone lacks:** The verifier sees $\pi$ in cleartext! If `f` reads hidden subtrees $H_t \subseteq S_t \setminus V_t$ that the client's capability $M$ forbids reading, sending $\pi$ in cleartext leaks $H_t$!
2. **Wilson Nguyen & Srinath Setty (2025/2026)** — *Neo and SuperNeo: Post-Quantum Folding with Pay-Per-Bit Costs over Small Fields* ([pdf](file:///Users/ember/paperbin/neo-superneo-pq-folding-small-fields-2026-242-v2026-08.pdf), [txt](file:///Users/ember/paperbin/neo-superneo-pq-folding-small-fields-2026-242-v2026-08.txt), [ePrint 2026/242](https://eprint.iacr.org/2026/242)) & **Balbás, Nitulescu, Plançon (2026)** — *ProtogaLattice: Constant-Round Lattice-Based Folding for General Polynomial Relations* ([pdf](file:///Users/ember/paperbin/protogalattice-2026-1317.pdf), [txt](file:///Users/ember/paperbin/protogalattice-2026-1317.txt), [ePrint 2026/1317](https://eprint.iacr.org/2026/1317)):
   - Remember [FOLDING-RECURSION-PRIMER.md](file:///Users/ember/dev/breadstuffs/docs/deos/FOLDING-RECURSION-PRIMER.md#L74-L100)'s two blockers: curve folding breaks post-quantum safety, while early `LatticeFold` broke small-field native arithmetic and pay-per-bit commitment costs!
   - **SuperNeo** breaks **both** barriers simultaneously: via norm-preserving embeddings of small-field vectors (Goldilocks $q = 2^{64} - 2^{32} + 1$ or Mersenne-61—already implemented in `Obend/Crypto` and `crates/obend-primitives`!) into Module-SIS Ajtai commitments, it folds general non-SIMD **CCS** (R1CS, Plonkish, AIR) with **pay-per-bit commitment costs**, **small-field sumcheck**, and **post-quantum security**; while **ProtogaLattice** shrinks the PCD recursion verifier circuit to **4 random-oracle calls** via constant-round algebraic folding!
   - Look at [Obend/Vault/WorldTree.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/WorldTree.lean#L317-L380): `obend` **already** decomposes 64-bit slots into short limbs and maintains per-chunk Module-SIS `ajtaiChunkCommit` alongside 16-ary `VerkleUmem` roots!
3. **Bünz, Chiesa, Mishra, Spooner (TCC '20)** — *Proof-Carrying Data from Accumulation Schemes* ([pdf](file:///Users/ember/paperbin/bunz2020-proof-carrying-data-from-accumulation-schemes-2002.07648.pdf), [arXiv:2002.07648](https://arxiv.org/abs/2002.07648)) & **Dalskov, Kallesøe, Khoshakhlagh (2026)** — *Authenticated Outsourced IVMPC* ([pdf](file:///Users/ember/paperbin/dalskov-kallesoe-khoshakhlagh2026-authenticated-outsourced-ivmpc.pdf)):
   - Lifts linear IVC chains to **DAG-structured PCD** (`Ξ* × Ξ* → Ξ*`), allowing sharded worker nodes to prove disjoint subtree transitions in parallel and fold them up the Verkle/Ajtai tree!

---

### 2.3 Three-Steps-Ahead Design II: **Split-Stream $\lambda^\bullet_{\text{ZK}}$ View-Transition Proofs Over Dynamic Verkle–Ajtai Trees**

We upgrade `Obend/Vault/{WorldTree,FrustumMembrane,Form}.lean` into **Verifiable Partial Views (`VPV`)**:

#### Step 1: Lift `WorldTree` from Fixed `4,096` Slots to Dynamic Sparse 16-Ary Verkle–Ajtai Trees (`•τ` Typed)
Replace `numChunks = 256` / `totalSlots = 4096` in [WorldTree.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/WorldTree.lean#L41-L49) with a dynamic, content-addressed, capability-tagged $\lambda^\bullet$ radix-16 tree over full 256-bit keys (`CellId × FieldId` hashed with `cSHAKE256`):
- Every internal and leaf node carries **dual commitments** (`DualNodeCommit`):
  1. A 32-byte `cSHAKE256` tag (for fast $O(\log_{16} |S|)$ host/CPU streaming and `seL4` hardware verification), **and**
  2. A short-norm Goldilocks **SuperNeo / Ajtai ring commitment** $\mathbf{c} = \mathbf{A} \cdot \phi(\lfloor \text{node} \rfloor) \bmod q$ with salted hiding coordinates (`SaltCoin` from [FrustumMembrane.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/FrustumMembrane.lean#L496-L504)), bound together by `SameOpening` ([Crypto/SameOpening.lean](file:///Users/ember/dev/obend/lean/Obend/Crypto/SameOpening.lean)).

#### Step 2: Split the $\lambda^\bullet$ Proof Stream Across the Capability Membrane (`π = π_vis ⋈ π_hid`)
When canonical `.obend` turn code $C$ executes `unauth` traversals and `auth` writes over $S_t$, every touched node $u$ is classified by the viewer's capability frustum $M$ (`canObserve` in [FrustumMembrane.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/FrustumMembrane.lean#L259-L262)):
- **Visible Stream $\pi_{\text{vis}}$ ($u \in \text{Reach}(M)$):** Sent in cleartext as a standard $\lambda^\bullet$ shallow-projection delta $\Delta V$, so the client directly updates its local 12 KB slice $V_t \mapsto V_{t+1}$ and runs local offline speculative turns against $V_{t+1}$!
- **Hidden Stream $\pi_{\text{hid}}$ ($u \notin \text{Reach}(M)$):** **Never leaves the cluster in cleartext!** Instead, the cluster runs $\lambda^\bullet$'s verifier replay $C_V(R_t, \pi_{\text{vis}} \bowtie \pi_{\text{hid}}) = (R_{t+1}, \Delta V)$ **inside a SuperNeo / ProtogaLattice PCD compliance predicate**, treating $\pi_{\text{hid}}$ (and the blinding salts of hidden leaves) as the **private low-norm witness** and $(R_t, R_{t+1}, \mathsf{hash}(C), \mathsf{hash}(M), \mathsf{hash}(\Delta V))$ as the **pinned public instance**!

#### Step 3: Authenticated Residual Membrane Certificates (`CertifiedPeval`)
Even better, apply this directly to `Obend/Vault/Form.lean` (`NExpr.peval` / `DistPred.pevalVat`):
- Today, when Alice sends Bob a partially evaluated residual `Form` $F_{\text{res}} = F.\mathsf{peval}(k_{\text{Alice}})$, Bob must *trust* that $k_{\text{Alice}}$ matches Alice's committed vault cells in $R_t$.
- With **Split-Stream $\lambda^\bullet_{\text{ZK}}$**, Alice accompanies $F_{\text{res}}$ with a constant-size SuperNeo proof attesting:
  $$\exists k_{\text{Alice}}, \pi_{\text{hid}}.\; \mathsf{OpensVerkleAjtai}(R_t, \pi_{\text{hid}}, k_{\text{Alice}}) \;\wedge\; F.\mathsf{peval}(k_{\text{Alice}}) = F_{\text{res}}$$
- **Payoff:**
  1. **Sublinear Client Bandwidth & Time:** Client stores only $R_t$ (32 B) + $V_t$ ($O(|V_t|)$), receives $\Delta V$ ($O(|\Delta V|)$) + one succinct PQ decider proof, and verifies in **$O(|\Delta V| + 1)$**—completely independent of whether $S$ is 1 MB or 100 TB!
  2. **Computational Soundness + Zero Knowledge:** By $\lambda^\bullet$'s security theorem (`gpads` Theorem 2) composed with SuperNeo's Module-SIS knowledge soundness + salted Ajtai hiding, a malicious cluster cannot forge a false $\Delta V$ or false residual `Form` without exhibiting an explicit `DualBreakWitness` (`cSHAKE256` collision $\lor$ Module-SIS short vector), while leaking **0 bits** of $S_t \setminus V_t$ beyond $\Delta V$ itself!
  3. **Map-Reduce Parallel Proving Across Shards:** Because PCD folds trees (`Ξ* × Ξ* → Ξ*`), shard workers fold hidden subtree evaluations independently per Verkle subtree and aggregate at the root without any single machine holding the 10 TB witness!

#### Concrete Lean 4 Interface for `Obend/Vault/VerifiablePartialView.lean`

```lean
/-- Public statement of a Verifiable Partial-View Transition over a Dual Verkle-Ajtai World Root -/
structure ViewTransitionClaim where
  preRoot      : DualRoot256          -- (verkleRoot_t, ajtaiRoot_t)
  postRoot     : DualRoot256          -- (verkleRoot_{t+1}, ajtaiRoot_{t+1})
  codeDigest   : Digest256            -- canonical Core4 / λ• program digest
  membraneRoot : Digest256            -- commitment to viewer's capability frustum M
  visibleDelta : ByteArray            -- Det-CBOR encoded ΔV (shallow λ• stream π_vis)

/-- A verified VPV proof guarantees that SOME hidden witness stream π_hid + salted openings
    replays `codeDigest` under λ• verifier semantics from `preRoot` to `(postRoot, visibleDelta)`,
    OR constructively extracts a cSHAKE256 collision or Module-SIS short vector. -/
theorem verifyViewTransition_sound_or_dualBreak
    (pp : SuperNeoParams) (claim : ViewTransitionClaim) (prf : SuccinctPcdCert)
    (hok : verifyViewTransition pp claim prf = true) :
    (∃ (π_hid : AuthStream) (S_pre S_post : SparseWorld),
      commitsDual pp S_pre claim.preRoot ∧
      commitsDual pp S_post claim.postRoot ∧
      lambdaAuthReplay claim.codeDigest claim.preRoot (interleave claim.visibleDelta π_hid)
        = .ok (claim.postRoot, claim.visibleDelta) ∧
      projectFrustum claim.membraneRoot S_post = applyViewDelta (projectFrustum claim.membraneRoot S_pre) claim.visibleDelta)
    ∨ DualBreakWitness pp
```

---

## 3. Pillar III: Sublinear / $O(1)$ Rollup Checking of Deep Capability Chains & Late-Epoch Revocation

### 3.1 Why Macaroons, Biscuits, `dregg-auth`, and `Obend/Polis/ZkBiscuit.lean` Hit a Wall

In autonomous multi-agent delegations (User $\to$ Workspace $\to$ Orchestrator $\to$ Subagent $\to$ Sandbox $\to$ Tool Gateway $\to$ Shard, depth $k = 8\text{--}64$):

| Scheme | Offline Attenuation | Token Size ($k$ hops) | Verifier Time | Lineage Privacy | Revocation Cost & Epoch Behavior |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Macaroons** ([Birgisson et al. NDSS '14](file:///Users/ember/paperbin/birgisson2014-macaroons.pdf)) | Yes (chained HMAC) | $O(k)$ | $O(k)$ | **None** (all caveats in cleartext) | **Centralized only** (verifier must hold root HMAC secret; fails cross-vat!) |
| **Biscuits / `dregg-auth` Hybrid** ([chain.rs](file:///Users/ember/dev/breadstuffs/dregg-auth/src/credential/chain.rs#L474-L530)) | Yes (Ed25519 $\wedge$ ML-DSA-65) | **$O(k)$ (~5.3 KB/hop PQ!)** | **$O(k)$ PQ sig checks** | **None** (all $k$ pubkeys & caveats public) | External blocklist of $k$ hop hashes; $O(k \log |R|)$ lookup |
| **Delegatable Anonymous Credentials** ([Belenkiy et al. CRYPTO '09](file:///Users/ember/paperbin/belenkiy2009-randomizable-proofs-delegatable-anonymous-credentials-crypto09.pdf); Crites–Lysyanskaya '19) | Yes (randomizable pairings / Groth–Sahai) | **$O(k)$** group elements | **$O(k)$ pairings** | **Full anonymity** (re-randomized per hop) | **Not post-quantum** (broken by Shor); still **$O(k)$** size & verify! |
| **`Obend/Polis/ZkBiscuit.lean` Today** ([ZkBiscuit.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/ZkBiscuit.lean#L539-L582)) | Specification only (`foldChain`) | $O(k)$ raw `Array Block` (no SNARK!) | $O(k \log |R|)$ | **Leaks deterministic `acc.lineage`** | **Epoch Trap:** `foldChain` embeds `rs : RevokedSet` at fold time! Cannot re-check a folded `CapAccumulator` when `RevokedRoot` advances! |
| **Design III: `ZkCapFold` (Ours)** | **Yes (PQ SuperNeo / ProtogaLattice PCD)** | **$O(1)$** (independent of $k$!) | **$O(1)$** | **Zero lineage leak + unlinkable across uses!** | **$O(1)$ verifier check against LIVE `RevokedRoot_e`** via Committed Hop-Nullifier Polynomial + LogUp\* Gap Disjointness! |

### 3.2 Catching the Subtle "Epoch-Revocation Trap" in Naive IVC Capability Rollups

Look closely at [Obend/Polis/ZkBiscuit.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/ZkBiscuit.lean#L565-L576):
```lean
def foldStep (rs : RevokedSet) (env : Nat → KleenePred3) (acc : CapAccumulator) (b : Block) :
    Option CapAccumulator :=
  if attenuationOk b acc && lineageLive rs (stepLineage acc.lineage b) && channelLive rs b then ...
```
Suppose Alice delegates to Bob at Monday epoch $e_1$ (folding step 1), Bob delegates to Carol at Tuesday epoch $e_2$ (folding step 2), …, down $k = 20$ hops to Agent $Z$ on Friday epoch $e_{20}$.
On Saturday (epoch $e_{21}$), **Bob is compromised**, so Alice inserts $\mathsf{credNul}(\text{lineage}_1)$ into `RevokedSet` ($R_{e_{20}} \mapsto R_{e_{21}}$)!
- **If non-revocation was checked inside `foldStep` at delegation time**, Agent $Z$'s step-1 fold was checked against *Monday's* $R_{e_1}$ (when Bob wasn't revoked!), so naive IVC either **unsoundly accepts** a capability whose ancestor was revoked on Saturday, OR forces Agent $Z$ to retain and re-prove all $k$ cleartext ancestor hops on *every* revocation epoch tick (destroying offline delegation privacy and $O(1)$ hop folding)!

### 3.3 Three-Steps-Ahead Design III: **Epoch-Decoupled Lattice-Folded Capability Rollups (`ZkCapFold`)**

We solve **both** offline $O(1)$ hop folding **and** live-epoch $O(1)$ cone revocation with **zero lineage leakage** by splitting capability verification into **(A) Hop-Time PQ PCD Folding** and **(B) Presentation-Time Polynomial Gap Disjointness**:

#### Phase A: Offline Delegation Hop $i \to i+1$ (SuperNeo / ProtogaLattice PCD Step)
Each capability holder $i$ holds:
1. A constant-size folded **SuperNeo / ProtogaLattice accumulator** $(\mathbb{U}_i, \mathbb{W}_i)$ attesting that there exists a valid chain $g, b_1, \dots, b_i$ rooted at `enrolledRootPk` where:
   - Every hop $j \le i$ verified its parent's hybrid/PQ signature (`SLH-DSA` / `ML-DSA-65` / `Jorts` from `qsag` or `dregg-pq`),
   - Rights strictly narrowed (`subMask b_j.rights acc_{j-1}.rights = true`),
   - First-party caveats were algebraically conjoined into a canonical reduced `DistPred` / `LawDial` guard commitment $C_{\text{pred}, i}$ (using `DistPred.pevalVat` / canonical BDD or interval bounds so caveat representation stays bounded!),
   - Current tail holder public key is $\mathsf{pk}_i$.
2. A **Blinded Hop-Nullifier Set Commitment** $C_{\text{nul}, i}$:
   Instead of discarding ancestor nullifiers (which breaks Saturday revocation!) or publishing them (which leaks lineage length $k$ and linkability!), the PCD state maintains a fixed-capacity ($2 K_{\max}$, e.g. $K_{\max} = 64$, padded with dummy distinct non-revokable tags $0$-prefixed so **even chain depth $k$ is hidden**!) short-norm Ajtai/multilinear vector commitment $C_{\text{nul}, i} = \mathsf{Commit}_{\text{Ajtai}}(\mathbf{n}_i; \mathbf{r}_i)$ to the hop nullifiers:
   $$\mathbf{n}_i = \big[\mathsf{credNul}(\ell_0), \mathsf{chanNul}(c_0), \dots, \mathsf{credNul}(\ell_i), \mathsf{chanNul}(c_i), \underbrace{\mathsf{dummy}_1, \dots}_{\text{pad to } 2K_{\max}}\big]$$
   At hop $i \to i+1$, delegator $i$ signs $(b_{i+1}, \mathsf{pk}_{i+1})$, runs **one** SuperNeo fold step updating $(\mathbb{U}_i, \mathbb{W}_i) \mapsto (\mathbb{U}_{i+1}, \mathbb{W}_{i+1})$, replaces one dummy slot in $\mathbf{n}_i$ with $(\mathsf{credNul}(\ell_{i+1}), \mathsf{chanNul}(c_{i+1}))$, **re-randomizes** the Ajtai blinding $\mathbf{r}_{i+1}$ (so $C_{\text{nul}, i+1}$ is unlinkable to $C_{\text{nul}, i}$!), and **erases $\mathbb{W}_i$ and all ancestor blocks** (only $\mathbf{n}_{i+1}$ of fixed size $2 K_{\max} = 128$ field elements—4 KB—is kept as private witness by the tip holder!).

#### Phase B: Live Presentation at Epoch $e$ Against `RevokedRoot_e` (Indexed Gap Tree + LogUp\*)
How does the tip holder prove in $O(1)$ verifier work against **today's** `RevokedRoot_e` (which may contain $10^7$ revoked nullifiers!) that $\forall x \in \mathbf{n}_k,\; x \notin \text{Revoked}_e$?
1. **Indexed Sorted-Gap `RevokedTree_e`:** Instead of `ZkBiscuit.lean`'s flat `Array Nat` ([ZkBiscuit.lean](file:///Users/ember/dev/obend/lean/Obend/Polis/ZkBiscuit.lean#L168-L171)), commit `RevokedSet` as an **Indexed Sorted-Interval Verkle/Ajtai Tree** whose leaves are the sorted adjacent pairs $\mathcal{G}_e = \{ (r_j, r_{j+1}) \mid 0 \le j \le |R_e| \}$ with sentinels $r_0 = 0, r_{|R_e|+1} = 2^{256} - 1$ and $r_j < r_{j+1}$.
   - *Key Mathematical Fact:* Since $r_j$ are strictly sorted elements of $R_e$, a 256-bit nullifier $x$ satisfies $x \notin R_e$ **if and only if** $\exists! j$ such that **$r_j < x < r_{j+1}$**!
2. **Batch Non-Membership via LogUp\* ([ePrint 2025/946](https://eprint.iacr.org/2025/946), [pdf](file:///Users/ember/paperbin/logup-star-2025-946.pdf)):**
   - The client fetches (or caches via PIR / bucket-opening) the $\le 2k$ bounding gap leaves $(r_{j_m}, r_{j_m + 1})$ from `RevokedRoot_e` (and updates cached openings across epochs in $O(|\Delta R|)$ without touching the server for untouched buckets!).
   - In the final SuperNeo decider proof $\pi_{\text{use}}$ bound to `FullPinnedPublicInputs` `(turnHash, enrolledRootPk, RevokedRoot_e, needRights, envCommit, presentationNullifier)`:
     - It folds the PCD accumulator $\mathbb{U}_k$,
     - Checks $2 K_{\max}$ Verkle/Ajtai gap-membership lookups $(r_{j_m}, r_{j_m + 1}) \in \text{RevokedRoot}_e$ and strict limb inequalities $r_{j_m} < \mathbf{n}_k[m] < r_{j_m + 1}$,
     - Evaluates the accumulated caveat `C_pred` on `env` $= \mathsf{true3}$ and `subMask needRights rights_k = true`, and
     - Emits a **domain-separated, unlinkable presentation nullifier** $\mathsf{presNul} = \mathsf{cSHAKE256}(\text{"ZKCAP.PRES/v1"}, \mathsf{sk}_k \parallel \text{turnHash})$ (preventing replay while keeping two presentations of the *same* capability chain to two turns 100% unlinkable!).

- **Result:** Verifier checks **one** $O(1)$ post-quantum SNARK decider against `(enrolledRootPk, RevokedRoot_e, turnHash, needRights)`! Ancestor revocation at *any* depth $0 \le j \le k$ at *any* later epoch $e$ **immediately kills the entire cone** (`revoke_ancestor_kills_cone` preserved verbatim!), while exposing **zero** intermediate public keys, **zero** intermediate caveats, **zero** chain length $k$, and **zero** cross-turn correlation!

---

## 4. Pillar IV: Orthogonal Persistence + Zero-Stall In-Flight Code & Schema Upgrade With Proof Carrying

### 4.1 Why Single-Node Bijections (`AlgEquiv`) and Static Gates (`Genealogy`) Cannot Upgrade a Live Distributed World

In a persistent distributed object substrate, an object's code and schema *will* evolve while:
1. Terabytes of cold shards sit in `WorldTree` buckets on disk,
2. Offline edge replicas hold uncommitted `pending` turns authored against schema $V_n$, and
3. Newly upgraded replicas already run schema $V_{n+1}$ (which may **split a field**, **add a new required metadata slot with default/complement**, **tighten an invariant**, or **replace a unary/list representation with a packed binary/SIMD representation**).

Look at what happens in `obend` today if you upgrade a `Kind` or `World` step from $V_1 \to V_2$:
- [Vault/Replay.lean](file:///Users/ember/dev/obend/lean/Obend/Vault/Replay.lean#L82-L83) says *"a log is replayed by the step that wrote it"*—you cannot relink a historical log or merge an offline $V_1$ fork into a $V_2$ tip!
- [Repair/AlgConfig.lean](file:///Users/ember/dev/obend/lean/Obend/Repair/AlgConfig.lean#L180-L188) (`AlgEquiv`) assumes $V_1 \simeq V_2$ is a **total isomorphism** (true for `UnaryNat ↔ BinNat`, **false** whenever $V_2$ adds a `country` field or tightens a `LawExpr`!).
- [Repair/DeltaLensRenew.lean](file:///Users/ember/dev/obend/lean/Obend/Repair/DeltaLensRenew.lean#L42-L53) (`DeltaLens S V`) handles only an asymmetric projection where $S$ already exists on one node; if a $V_1$ peer edits $V$ and overwrites it blindly without an edit-aware complement, concurrent $V_2$-only edits or element reorderings get clobbered!

### 4.2 Four Papers That Unlock Zero-Stall Proof-Carrying Distributed Evolution

1. **Chandrasekhar Boyapati, Barbara Liskov, Liuba Shrira, Chuang-Hue Moh, Steven Richman (OOPSLA '03)** — *Lazy Modular Upgrades in Persistent Object Stores* (*Thor*, [pdf](file:///Users/ember/paperbin/boyapati-liskov-shrira2003-lazy-modular-upgrades-persistent-object-stores-oopsla03.pdf), [txt](file:///Users/ember/paperbin/boyapati-liskov-shrira2003-lazy-modular-upgrades-persistent-object-stores-oopsla03.txt), [DOI](https://doi.org/10.1145/949305.949341)):
   - Proves **Upgrade Modularity Condition M1**: executing persistent transform functions `TF(x)` **lazily on first object touch** (never stopping the world!) is observationally equivalent to an atomic stop-the-world upgrade `[TF(all); AppTx]` whenever `TF` respects **ownership-type encapsulation** (accessing only `x` and its owned sub-cells, which `Core4`'s linear/ownership types + `WorldTree` cell footprints enforce statically!).
2. **Sameer Ajmani, Barbara Liskov, Liuba Shrira (ECOOP '06)** — *Modular Software Upgrades for Distributed Systems* (*Upstart*, [pdf](file:///Users/ember/paperbin/ajmani-liskov-shrira2006-modular-software-upgrades-distributed-systems-ecoop06.pdf), [txt](file:///Users/ember/paperbin/ajmani-liskov-shrira2006-modular-software-upgrades-distributed-systems-ecoop06.txt), [DOI](https://doi.org/10.1007/11785477_26)) & **Wyns, Bauwens, Gonzalez Boix (2026)** — *Dynamic Software Updates using CRDTs* ([pdf](file:///Users/ember/paperbin/dsu-using-crdts2026-2606.10920.pdf), [arXiv:2606.10920](https://arxiv.org/abs/2606.10920)):
   - Introduces **Past and Future Simulation Objects (`pastSO` / `futureSO`)** backed by a relational invariant $I(O_{\text{old}}, O_{\text{new}})$, mapping function $I(O_{\text{old}}, \mathsf{MF}(O_{\text{old}}))$, and **bidirectional shadow mutators** (`$m` on $T_{\text{new}}$, `$p` on $T_{\text{old}}$) satisfying:
     $$\mathsf{pre}_m(O_{\text{old}}) \wedge I(O_{\text{old}}, O_{\text{new}}) \implies \mathsf{pre}_{\$m}(O_{\text{new}}) \;\wedge\; I(O_{\text{old}}.m, O_{\text{new}}.\$m)$$
     so $V_n$ and $V_{n+1}$ replicas interoperate asynchronously in mixed mode for arbitrarily long offline windows!
3. **Martin Hofmann, Benjamin Pierce, Daniel Wagner (POPL '12)** — *Edit Lenses* ([pdf](file:///Users/ember/paperbin/hofmann-pierce-wagner2012-edit-lenses-popl12.pdf), [txt](file:///Users/ember/paperbin/hofmann-pierce-wagner2012-edit-lenses-popl12.txt), [DOI](https://doi.org/10.1145/2103656.2103715)), **Project Cambria** ([txt](file:///Users/ember/paperbin/litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt)), & **Matsuda, Nguyen, Wang (2026)** — *Lenses for Partially-Specified States* ([pdf](file:///Users/ember/paperbin/lenses-partially-specified-states2026-2601.04573.pdf), [arXiv:2601.04573](https://arxiv.org/abs/2601.04573)):
   - Translates **monoid actions of edits** $\partial X \times C \to \partial Y \times C$ via a tiny **complement $C$** (never shipping whole states!), preserving list/container alignments (`reorder` vs `del+ins`!) and composing across multi-version chains $V_1 \leftrightarrow V_2 \leftrightarrow V_3$ while partial-state intention ordering ($\Omega \le v$) merges concurrent multi-view edits cleanly!
4. **Plante, Paul, Viola, Kavvos, Ringer (2026)** — *Algebraic & Coalgebraic Proof Repair* ([pdf](file:///Users/ember/paperbin/plante-ringer2026-algebraic-coalgebraic-proof-repair-2610.36669.pdf), [txt](file:///Users/ember/paperbin/plante-ringer2026-algebraic-coalgebraic-proof-repair-2610.36669.txt), [arXiv:2610.36669](https://arxiv.org/abs/2610.36669)) + `Obend/Repair/QuotAssembly.lean` + `Obend/Judge/Genealogy.lean`:
   - Repairs inductive folds (`repair_by_instantiation`), coinductive stream/process bisimulations (`coind_ok`), and realizability quotients (`EffectiveQuotient.canonCode` reducing by `rfl`!) across representation changes, while `Genealogy` enforces floor non-regression and explicit `LobCost` accounting!

---

### 4.3 Three-Steps-Ahead Design IV: **Proof-Carrying Bi-Simulated Edit-Lens Envelopes (`UpgradeEnvelope`) & Lazy `WorldTree` Relinking**

We fuse all four into a first-class, kernel-checked `UpgradeEnvelope V_n V_{n+1}` transaction in `Obend`:

```mermaid
sequenceDiagram
    participant Old as Offline Replica (v_n)
    participant Lens as Certified Edit-Lens Envelope (V_n ⇄_C V_{n+1})
    participant New as Upgraded Vault / Cluster (v_{n+1})
    participant Tree as WorldTree 256+ Sparse Buckets

    Note over New,Tree: 1. Zero-Stall Install (No World Stop!)
    New->>New: Judge.Genealogy checks UpgradeEnvelope (floors kept + I(x, MF x) + LobCost)
    New->>Tree: Root records epoch v_{n+1} + EnvelopeDigest; cold v_n buckets UNTOUCHED!
    Note over Old,New: 2. Bidirectional Asynchronous Mixed-Mode Operation
    Old->>Lens: Emits v_n shadow edit δ_n (tagged epoch = n)
    Lens->>New: putR(δ_n, complement c) -> (δ_{n+1}, c') preserving I & FloorSpec!
    New->>Lens: Emits v_{n+1} shadow edit δ_{n+1}
    Lens->>Old: putL(δ_{n+1}, c') -> (δ_n', c'') (or explicit Upstart DisallowRefusal if narrowed!)
    Note over New,Tree: 3. Lazy Thor M1 Bucket Transformation on First Touch
    New->>Tree: Touch cold v_n cell x -> apply tracked MF.tracker(x) in O(|x|), update Verkle/Ajtai leaf!
```

#### Exact Structure of a Proof-Carrying `UpgradeEnvelope` (`Obend/Vault/UpgradeEnvelope.lean`)

An upgrade from `(State_n, Op_n, Gate_n)` to `(State_{n+1}, Op_{n+1}, Gate_{n+1})` is admitted by `Obend.Judge.registry` (`upgrade-envelope@1`) **iff** it supplies:

1. **Tracked State & Complement Carrier (`QuotAssembly` + `Thor` Encapsulation)**:
   - A `CodeTracker`-backed migration assembly `migrate : AsmHom State_n (State_{n+1} × Complement)` whose `tracker` runs in $O(|x|)$ on raw `DetCbor` cell bytes and reads **only** the cell's owned footprint (`thor_encapsulated : FootprintLocal migrate`), guaranteeing **Boyapati–Liskov–Shrira Condition M1**: lazy on-touch migration of cold `WorldTree` buckets commutes observationally with all $V_{n+1}$ turns!
2. **Symmetric Complemented Edit Lens (`Hofmann–Pierce–Wagner` + `Upstart` Shadow Simulation)**:
   - Monoid actions $\mathsf{act}_n : \text{Op}_n \to \text{State}_n \rightharpoonup \text{State}_n$ and $\mathsf{act}_{n+1} : \text{Op}_{n+1} \to \text{State}_{n+1} \rightharpoonup \text{State}_{n+1}$,
   - Forward edit translator (`pastSO` adapter for late-arriving offline $V_n$ turns!):
     $$\mathsf{liftEdit} : \text{Op}_n \times \text{Complement} \to \text{Except}\;\text{UpgradeRefusal}\;(\text{Op}_{n+1} \times \text{Complement})$$
   - Backward edit translator (`futureSO` adapter so un-upgraded $V_n$ edge devices keep receiving live deltas!):
     $$\mathsf{projectEdit} : \text{Op}_{n+1} \times \text{Complement} \to \text{Except}\;\text{UpgradeRefusal}\;(\text{Op}_n \times \text{Complement})$$
   - **Coherence & Simulation Laws (Kernel-Checked):**
     - *Forward Simulation (`Upstart` Disallow-Free Direction for Widening/Isomorphic Upgrades):* If $(s_{n+1}, c) \sim_I s_n$ and $\mathsf{act}_n(\delta_n, s_n) = \mathsf{some}\;s_n'$, then $\mathsf{liftEdit}(\delta_n, c) = \mathsf{ok}(\delta_{n+1}, c')$ produces $\mathsf{act}_{n+1}(\delta_{n+1}, s_{n+1}) = \mathsf{some}\;s_{n+1}'$ with $(s_{n+1}', c') \sim_I s_n'$!
     - *Tightening Asymmetry (`Uwueave/Seams.lean` `schema_widening_iconfluent` vs `schema_tightening_not_iconfluent`):* When $V_{n+1}$ tightens an invariant (a genuine semantic restriction), $\mathsf{liftEdit}$ checks the new delta-guard first and returns a typed `UpgradeRefusal.tightenedFloor` (routing into Gallifrey's `contingent` handler on the offline $V_n$ replica rather than silently dropping data or stalling the cluster!).
3. **Scar-Free Proof & Floor Transport (`AlgConfig`/`CoalgConfig` + `Genealogy.Succeeds`)**:
   - Carries `Genealogy.Succeeds Gate_n s_{n+1} Gate_{n+1} L` ([Genealogy.lean](file:///Users/ember/dev/obend/lean/Obend/Judge/Genealogy.lean#L312-L319)): every genesis safety and corrigibility floor (`revert_admitted`, asset conservation, capability non-amplification) is transported across $I(s_n, (s_{n+1}, c))$ (via `AlgConfig.elimProp_repair_ok` / `CoalgConfig.coind_ok` for representation changes, and `DeltaLens.liftIntention_stays` for record extensions) with explicit `LobCost` labeling!
4. **Version-Tagged Log Relinking (Closing `Replay.lean:82`!)**:
   - Every log entry and capability carries `(schemaEpoch : Nat, envelopeChainDigest : Digest256)`. Replaying a historical log spanning epochs $0 \dots E$ streams edits through the registered `UpgradeEnvelope` chain `liftEdit_{e -> e+1}` without ever rewriting historical hashes or invalidating compacted retention anchors!

---

## 5. Master Archive Ledger: 20 New Papers Added to `~/paperbin/` + Key Existing Holdings

All 20 newly archived papers below were verified as valid `%PDF` binaries and paired with `pdftotext` `.txt` extractions in `/Users/ember/paperbin/` with **zero overwrites**:

### 5.1 Newly Archived Primary Papers (`20` `.pdf` + `.txt` Pairs)

| # | Pillar | Citation & Public Link | Local `~/paperbin/` `.pdf` & `.txt` |
|---:|:---:|---|---|
| 1 | **I** | Burckhardt, Fähndrich, Leijen, Wood (ECOOP '12), *Cloud Types for Eventual Consistency* — [DOI:10.1007/978-3-642-31057-7_14](https://doi.org/10.1007/978-3-642-31057-7_14) | [burckhardt2012-cloud-types-eventual-consistency.pdf](file:///Users/ember/paperbin/burckhardt2012-cloud-types-eventual-consistency.pdf) · [.txt](file:///Users/ember/paperbin/burckhardt2012-cloud-types-eventual-consistency.txt) |
| 2 | **I** | Burckhardt, Gotsman, Yang, Zawirski (POPL '14), *Replicated Data Types: Specification, Verification, Optimality* — [DOI:10.1145/2535838.2535848](https://doi.org/10.1145/2535838.2535848) | [burckhardt2014-replicated-data-types-spec-verif-optimality.pdf](file:///Users/ember/paperbin/burckhardt2014-replicated-data-types-spec-verif-optimality.pdf) · [.txt](file:///Users/ember/paperbin/burckhardt2014-replicated-data-types-spec-verif-optimality.txt) |
| 3 | **I** | Burckhardt, Leijen, Protzenko, Fähndrich (ECOOP '15), *Global Sequence Protocol: A Robust Abstraction for Replicated Shared State* — [DOI:10.4230/LIPIcs.ECOOP.2015.999](https://doi.org/10.4230/LIPIcs.ECOOP.2015.999) | [burckhardt2015-global-sequence-protocol-gsp.pdf](file:///Users/ember/paperbin/burckhardt2015-global-sequence-protocol-gsp.pdf) · [.txt](file:///Users/ember/paperbin/burckhardt2015-global-sequence-protocol-gsp.txt) |
| 4 | **I** | Weidner, Miller, Meiklejohn (ICFP / PaPoC '20), *Composing and Decomposing Op-Based CRDTs with Semidirect Products* — [arXiv:2004.04303](https://arxiv.org/abs/2004.04303) | [weidner2020-composing-decomposing-crdts-semidirect-products-2004.04303.pdf](file:///Users/ember/paperbin/weidner2020-composing-decomposing-crdts-semidirect-products-2004.04303.pdf) · [.txt](file:///Users/ember/paperbin/weidner2020-composing-decomposing-crdts-semidirect-products-2004.04303.txt) |
| 5 | **I** | Li, Porto, Clement, Gehrke, Preguiça, Rodrigues (OSDI '12), *Making Geo-Replicated Systems Fast as Possible, Consistent when Necessary* (*RedBlue*) — [USENIX OSDI '12](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/li) | [li2012-redblue-consistency-fast-when-possible-osdi12.pdf](file:///Users/ember/paperbin/li2012-redblue-consistency-fast-when-possible-osdi12.pdf) · [.txt](file:///Users/ember/paperbin/li2012-redblue-consistency-fast-when-possible-osdi12.txt) |
| 6 | **I** | Gotsman, Yang, Ferreira, Najafzadeh, Shapiro (POPL '16), *'Cause I'm Strong Enough: Reasoning about Consistency Choices in Distributed Systems* (*CISE*) — [DOI:10.1145/2837614.2837625](https://doi.org/10.1145/2837614.2837625) | [gotsman2016-cise-reasoning-consistency-choices-popl16.pdf](file:///Users/ember/paperbin/gotsman2016-cise-reasoning-consistency-choices-popl16.pdf) · [.txt](file:///Users/ember/paperbin/gotsman2016-cise-reasoning-consistency-choices-popl16.txt) |
| 7 | **I/II** | Milano & Myers (PLDI '18), *MixT: A Language for Mixing Consistency in Geodistributed Transactions* — [DOI:10.1145/3192366.3192375](https://doi.org/10.1145/3192366.3192375) | [milano-myers2018-mixt-mixing-consistency-geodistributed-pldi18.pdf](file:///Users/ember/paperbin/milano-myers2018-mixt-mixing-consistency-geodistributed-pldi18.pdf) · [.txt](file:///Users/ember/paperbin/milano-myers2018-mixt-mixing-consistency-geodistributed-pldi18.txt) |
| 8 | **I** | Milano, Recto, Magrino, Myers (SNAPL '19), *A Tour of Gallifrey, a Language for Geodistributed Programming* — [DOI:10.4230/LIPIcs.SNAPL.2019.11](https://doi.org/10.4230/LIPIcs.SNAPL.2019.11) | [milano2019-tour-of-gallifrey-snapl19.pdf](file:///Users/ember/paperbin/milano2019-tour-of-gallifrey-snapl19.pdf) · [.txt](file:///Users/ember/paperbin/milano2019-tour-of-gallifrey-snapl19.txt) |
| 9 | **I** | Kaki, Priya, Sivaramakrishnan, Jagannathan (OOPSLA '19), *Mergeable Replicated Data Types* (*MRDTs / Quark*) — [DOI:10.1145/3360580](https://doi.org/10.1145/3360580) | [kaki2019-mergeable-replicated-data-types-oopsla19.pdf](file:///Users/ember/paperbin/kaki2019-mergeable-replicated-data-types-oopsla19.pdf) · [.txt](file:///Users/ember/paperbin/kaki2019-mergeable-replicated-data-types-oopsla19.txt) |
| 10 | **I** | Soundarapandian, Kamath, Nagar, Sivaramakrishnan (PLDI '22), *Certified Mergeable Replicated Data Types* — [arXiv:2203.14518](https://arxiv.org/abs/2203.14518) · [DOI:10.1145/3519939.3523735](https://doi.org/10.1145/3519939.3523735) | [soundarapandian2022-certified-mergeable-replicated-data-types-2203.14518.pdf](file:///Users/ember/paperbin/soundarapandian2022-certified-mergeable-replicated-data-types-2203.14518.pdf) · [.txt](file:///Users/ember/paperbin/soundarapandian2022-certified-mergeable-replicated-data-types-2203.14518.txt) |
| 11 | **I** | Laddad, Power, Milano, Cheung, Hellerstein (OOPSLA '22), *Katara: Synthesizing CRDTs with Verified Lifting* — [arXiv:2205.12425](https://arxiv.org/abs/2205.12425) · [DOI:10.1145/3563336](https://doi.org/10.1145/3563336) | [laddad2022-katara-synthesizing-crdts-verified-lifting-2205.12425.pdf](file:///Users/ember/paperbin/laddad2022-katara-synthesizing-crdts-verified-lifting-2205.12425.pdf) · [.txt](file:///Users/ember/paperbin/laddad2022-katara-synthesizing-crdts-verified-lifting-2205.12425.txt) |
| 12 | **I/II** | Kuessner, Mogk, Wickert, Mezini (ECOOP '23), *Algebraic Replicated Data Types: Programming Secure Local-First Software* — [DOI:10.4230/LIPIcs.ECOOP.2023.8](https://doi.org/10.4230/LIPIcs.ECOOP.2023.8) | [kuessner2023-algebraic-replicated-data-types-secure-local-first-ecoop23.pdf](file:///Users/ember/paperbin/kuessner2023-algebraic-replicated-data-types-secure-local-first-ecoop23.pdf) · [.txt](file:///Users/ember/paperbin/kuessner2023-algebraic-replicated-data-types-secure-local-first-ecoop23.txt) |
| 13 | **I** | Haas, Mogk, Yanakieva, Bieniusa, Mezini (OOPSLA '23), *LoRe: A Programming Model for Verifiably Safe Local-First Software* — [arXiv:2304.07133](https://arxiv.org/abs/2304.07133) | [koehler-salvaneschi2023-lore-verifiably-safe-local-first-2304.07133.pdf](file:///Users/ember/paperbin/koehler-salvaneschi2023-lore-verifiably-safe-local-first-2304.07133.pdf) · [.txt](file:///Users/ember/paperbin/koehler-salvaneschi2023-lore-verifiably-safe-local-first-2304.07133.txt) |
| 14 | **II** | Miller, Hicks, Katz, Shi (POPL '14), *Authenticated Data Structures, Generically* ($\lambda^\bullet$) — [DOI:10.1145/2535838.2535851](https://doi.org/10.1145/2535838.2535851) | [miller2014-authenticated-data-structures-generically-popl14.pdf](file:///Users/ember/paperbin/miller2014-authenticated-data-structures-generically-popl14.pdf) · [.txt](file:///Users/ember/paperbin/miller2014-authenticated-data-structures-generically-popl14.txt) |
| 15 | **II/III** | Bünz, Chiesa, Mishra, Spooner (TCC '20), *Proof-Carrying Data from Accumulation Schemes* — [arXiv:2002.07648](https://arxiv.org/abs/2002.07648) | [bunz2020-proof-carrying-data-from-accumulation-schemes-2002.07648.pdf](file:///Users/ember/paperbin/bunz2020-proof-carrying-data-from-accumulation-schemes-2002.07648.pdf) · [.txt](file:///Users/ember/paperbin/bunz2020-proof-carrying-data-from-accumulation-schemes-2002.07648.txt) |
| 16 | **III** | Belenkiy, Camenisch, Chase, Kohlweiss, Lysyanskaya, Shacham (CRYPTO '09), *Randomizable Proofs and Delegatable Anonymous Credentials* — [DOI:10.1007/978-3-642-03356-8_7](https://doi.org/10.1007/978-3-642-03356-8_7) | [belenkiy2009-randomizable-proofs-delegatable-anonymous-credentials-crypto09.pdf](file:///Users/ember/paperbin/belenkiy2009-randomizable-proofs-delegatable-anonymous-credentials-crypto09.pdf) · [.txt](file:///Users/ember/paperbin/belenkiy2009-randomizable-proofs-delegatable-anonymous-credentials-crypto09.txt) |
| 17 | **IV** | Boyapati, Liskov, Shrira, Moh, Richman (OOPSLA '03), *Lazy Modular Upgrades in Persistent Object Stores* (*Thor*) — [DOI:10.1145/949305.949341](https://doi.org/10.1145/949305.949341) | [boyapati-liskov-shrira2003-lazy-modular-upgrades-persistent-object-stores-oopsla03.pdf](file:///Users/ember/paperbin/boyapati-liskov-shrira2003-lazy-modular-upgrades-persistent-object-stores-oopsla03.pdf) · [.txt](file:///Users/ember/paperbin/boyapati-liskov-shrira2003-lazy-modular-upgrades-persistent-object-stores-oopsla03.txt) |
| 18 | **IV** | Ajmani, Liskov, Shrira (ECOOP '06), *Modular Software Upgrades for Distributed Systems* (*Upstart*) — [DOI:10.1007/11785477_26](https://doi.org/10.1007/11785477_26) | [ajmani-liskov-shrira2006-modular-software-upgrades-distributed-systems-ecoop06.pdf](file:///Users/ember/paperbin/ajmani-liskov-shrira2006-modular-software-upgrades-distributed-systems-ecoop06.pdf) · [.txt](file:///Users/ember/paperbin/ajmani-liskov-shrira2006-modular-software-upgrades-distributed-systems-ecoop06.txt) |
| 19 | **IV** | Hofmann, Pierce, Wagner (POPL '12), *Edit Lenses* — [DOI:10.1145/2103656.2103715](https://doi.org/10.1145/2103656.2103715) | [hofmann-pierce-wagner2012-edit-lenses-popl12.pdf](file:///Users/ember/paperbin/hofmann-pierce-wagner2012-edit-lenses-popl12.pdf) · [.txt](file:///Users/ember/paperbin/hofmann-pierce-wagner2012-edit-lenses-popl12.txt) |
| 20 | **IV** | Plante, Paul, Viola, Kavvos, Ringer (2026), *Algebraic & Coalgebraic Proof Repair* — [arXiv:2610.36669](https://arxiv.org/abs/2610.36669) | [plante-ringer2026-algebraic-coalgebraic-proof-repair-2610.36669.pdf](file:///Users/ember/paperbin/plante-ringer2026-algebraic-coalgebraic-proof-repair-2610.36669.pdf) · [.txt](file:///Users/ember/paperbin/plante-ringer2026-algebraic-coalgebraic-proof-repair-2610.36669.txt) |

### 5.2 Key Companion Papers Already Present in `~/paperbin/`

- **Post-Quantum Small-Field Folding & Lookups:** Nguyen & Setty *Neo and SuperNeo* ([neo-superneo-pq-folding-small-fields-2026-242-v2026-08.pdf](file:///Users/ember/paperbin/neo-superneo-pq-folding-small-fields-2026-242-v2026-08.pdf), [ePrint 2026/242](https://eprint.iacr.org/2026/242)); Balbás, Nitulescu, Plançon *ProtogaLattice* ([protogalattice-2026-1317.pdf](file:///Users/ember/paperbin/protogalattice-2026-1317.pdf), [ePrint 2026/1317](https://eprint.iacr.org/2026/1317)); *Cyclo* ([cyclo-lattice-folding-2026-359.pdf](file:///Users/ember/paperbin/cyclo-lattice-folding-2026-359.pdf)); *Symphony* ([symphony-lattice-higharity-folding-2025-1905.pdf](file:///Users/ember/paperbin/symphony-lattice-higharity-folding-2025-1905.pdf)); Kothapalli et al. *Nova* ([kothapalli-2022-nova-recursive-zk-folding-schemes-2021-370.pdf](file:///Users/ember/paperbin/kothapalli-2022-nova-recursive-zk-folding-schemes-2021-370.pdf)); *LogUp\** ([logup-star-2025-946.pdf](file:///Users/ember/paperbin/logup-star-2025-946.pdf), [ePrint 2025/946](https://eprint.iacr.org/2025/946)); Haböck *LogUp* ([logup-2022-1530.pdf](file:///Users/ember/paperbin/logup-2022-1530.pdf)).
- **Patch Theory, BFT CRDTs & Certified Consensus Reconfiguration:** Mimram & Di Giusto ([mimram-digiusto2013-categorical-theory-of-patches.pdf](file:///Users/ember/paperbin/mimram-digiusto2013-categorical-theory-of-patches.pdf)); Weidner & Kleppmann *Fugue* ([weidner-kleppmann2023-fugue-minimizing-interleaving.pdf](file:///Users/ember/paperbin/weidner-kleppmann2023-fugue-minimizing-interleaving.pdf), [arXiv:2305.00583](https://arxiv.org/abs/2305.00583)); Kleppmann et al. *Tree Move* ([kleppmann2022-highly-available-move-operation-replicated-trees.pdf](file:///Users/ember/paperbin/kleppmann2022-highly-available-move-operation-replicated-trees.pdf)) & *BFT CRDTs* ([kleppmann2022-making-crdts-byzantine-fault-tolerant.pdf](file:///Users/ember/paperbin/kleppmann2022-making-crdts-byzantine-fault-tolerant.pdf)); Honoré et al. *Adore* ([honore2022-adore-atomic-distributed-objects-certified-reconfiguration.pdf](file:///Users/ember/paperbin/honore2022-adore-atomic-distributed-objects-certified-reconfiguration.pdf), [DOI:10.1145/3519939.3523444](https://doi.org/10.1145/3519939.3523444)); Qiu et al. *LiDO* ([qiu2024-lido-linearizable-byzantine-distributed-objects.pdf](file:///Users/ember/paperbin/qiu2024-lido-linearizable-byzantine-distributed-objects.pdf), [DOI:10.1145/3656423](https://doi.org/10.1145/3656423)).
- **Lenses, DSU & Capabilities:** Birgisson et al. *Macaroons* ([birgisson2014-macaroons.pdf](file:///Users/ember/paperbin/birgisson2014-macaroons.pdf)); Miller *Robust Composition* ([miller2006-robust-composition-thesis.pdf](file:///Users/ember/paperbin/miller2006-robust-composition-thesis.pdf)); Litt et al. *Cambria* ([litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt](file:///Users/ember/paperbin/litt-vanhardenberg-henry2020-project-cambria-translate-data-with-lenses.txt)); Clarke *Delta Lenses as Coalgebras* ([clarke2021-delta-lenses-coalgebras-comonad.pdf](file:///Users/ember/paperbin/clarke2021-delta-lenses-coalgebras-comonad.pdf)); Matsuda, Nguyen, Wang *Partial-State Lenses* ([lenses-partially-specified-states2026-2601.04573.pdf](file:///Users/ember/paperbin/lenses-partially-specified-states2026-2601.04573.pdf), [arXiv:2601.04573](https://arxiv.org/abs/2601.04573)); Wyns, Bauwens, Gonzalez Boix *DSU using CRDTs* ([dsu-using-crdts2026-2606.10920.pdf](file:///Users/ember/paperbin/dsu-using-crdts2026-2606.10920.pdf), [arXiv:2606.10920](https://arxiv.org/abs/2606.10920)).

---

## 6. Concrete Cutover Roadmap for `obend` & `dregg` (Replacing In Place, Zero `*V2` Wrappers)

Per `obend`'s constitutional rule (*"Nothing Lands Beside; Everything Replaces"*):

1. **Replace `Vault/Branch.lean`'s 3-op `confluentLaw` + Left-Biased Tip Replay with `SS-GSP` (`Obend/Vault/Branch.lean` & `Obend/Core/Ty.lean`):**
   - Add consistency-integrity grades $\mathcal{L}_C$ to `Core.Ty`, enforce MixT non-tainting in `Core/Bidirectional.lean`, implement `SemidirectRDT` ($C_{\text{data}} \rtimes_\triangleright C_{\text{acl}}$) so causal-before-revocation writes survive while concurrent-with-revocation writes deterministically become `noop` symmetrically on both sides, and wire GSP `confirmed · pending` compaction + CISE `Mandate` escrow tokens.
2. **Generalize `Vault/WorldTree.lean` (`4,096` Slots $\to$ Sparse 256-Bit Keyed $\lambda^\bullet$ Verkle–Ajtai Tree) & Weld `SuperNeo` PCD (`Obend/Crypto/DualSpine.lean` + `crates/obend-crypto-exec`):**
   - Lift `WorldTree` to unbounded key-depth 16-ary sparse nodes with salted Ajtai + `cSHAKE256` dual tags, and compile `Form.peval` / `Frustum.project` / `DerivedCell` into Split-Stream $\lambda^\bullet_{\text{ZK}}$ `ViewTransitionClaim` proofs over Goldilocks `SuperNeo` (`crates/obend-crypto-exec`).
3. **Turn `Obend/Polis/ZkBiscuit.lean` & `dregg-auth` into Real $O(1)$ `ZkCapFold`:**
   - Replace `RevokedSet`'s flat `Array Nat` with an Indexed Sorted-Gap Verkle–Ajtai tree (`r_j < x < r_{j+1}`), fold hops offline into a constant-size Goldilocks `SuperNeo` accumulator + blinded $2 K_{\max}$ hop-nullifier commitment, and check live-epoch non-revocation in $O(1)$ via `LogUp*` in the presentation decider.
4. **Close `Vault/Replay.lean:82` via `UpgradeEnvelope` (`Obend/Repair/` + `Obend/Judge/Genealogy.lean`):**
   - Fuse `QuotAssembly`, `AlgConfig`/`CoalgConfig`, `Hofmann–Pierce–Wagner` complemented edit lenses, and `Upstart`/`Thor` lazy bucket migration into `upgrade-envelope@1` in `Obend.Judge.registry`, enabling zero-stall mixed-version gossip and lazy on-touch `WorldTree` migration with full floor preservation.
