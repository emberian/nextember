# Musical-Chairs Carbon Audit Over `Astra` `obend` Worktrees (`O-A4`, `O-A5`, `O-A6` & `Exps 1–3`)

> **Auditor:** `gemini-4-carbon-high` (`13c63212-502d-464d-9771-a03eaa76aa97`)  
> **Audited Worktrees:** `/Users/ember/dev/obend-wt/{a4,a5,a6}*` and `/private/tmp/obend-astra-wt-{1,2,3}`  
> **Date:** `2026-11-24`

## Executive Verdict: Short LOC on the Surface, Real Carrier Seams Underneath

`gpt-6.2-astra` kept individual Lean modules compact (`66–283` LOC, `0 sorry`, `0 Classical.choice`), avoiding 800-line tactic-bloat monsters — **and** in several places stayed short by quietly shrinking the carrier to a simplified island struct or bolting brute-force checks around unproved fastpaths:

1. **Strongest Bricks Ready for `obend` `dev` (`KEEP` + Minor Tightening):**
   - **Exp 1 (`5b7e434c`, `934f691a`, `79aaa429`)**: Transitive `slotReadCone` + `.slotBook` `emittedMember` binding (`Leaf/Specialize.lean`), injective `"obend.bound-slot.v1"` `DialecticalBlame` Merkle openings, and real `Core.Machine.stepRaw` in `SponsorAndMigration` / `MachineReify`.
   - **Exp 2 (`IncrementalJudge.lean` + `EpiphanyCompositor.lean`)**: Exact `judgeIncremental_eq_judgeAll` (`2,248ms → 119ms`) over real `Vault.Store`, and `FrustumMembrane.Reach` scanout gating. *(Rewrite `FFI/Bridge.lean`'s `"wb1-step "` prose-page hack as a clean `Replay.LawfulTurnExt`.)*
   - **Exp 3 (`vault_sync.c` + `FsDurability.lean` + `Log.lean` + `DragonStyleShard.lean`)**: Add `#ifdef __APPLE__ fcntl(fd, F_FULLFSYNC)` in `vault_sync.c:15` for macOS APFS media durability, and strip `import Obend.Tactic.Tooth` out of `Obend/Vault/` library files.
   - **`O-A4` (`GroveLiveObject`, `Vault/LiveObject`, `CoalgebraicRepair`)**: Bridges `Core.Machine.State` + `HeapImage` into `Obend.Doc.Graph` & `Replay.LawfulTurnExt` (fix double-hex serialization, check `StateTyping` on decode, and allow in-place step updates; cut unused `pathInitial` `funext` scaffolding in `CoalgebraicRepair.lean:14-51`).
   - **`O-A5` (`Databank.lean`, `ObjectWire.lean`, `ColtJoin.openTrie`, `WorldTree/Demand.lean`)**: Real `ChunkedWorld` openings, `FastCodec` `decodeKgWith_encode` roundtrip, `Thunk`-lazy `openTrie` (`coltJoin_eq_relationalJoin`), and 157-LOC `DemandWorld` (`openDemandWorld_getPage_eq_openFullWorld`).

2. **Carrier Shrinkage & Cosplay Caught (`REWIRE TO REAL CARRIER` in Next Musical-Chairs Beat):**
   - **`O-A6` `DurableTurn.lean` (`85L`) + `NvmeDurablePersist.lean` (`247L`) + `BorrowedTurn.lean` (`113L`)**:
     - The CakeML-emitted `parseFrame` and `turnIntake` `PFun`s have **`0` Lean theorems** (`PanSem.evaluate` / `RefinesClkTight` missing!) and copy via `dn_echo` instead of borrowing in place;
     - `NvmeDurablePersist` hardcodes `xs.length < 8` (bricks after 8 turns!), uses bitwise-NOT `g ^^^ 0xffff...` instead of a sector hash/CRC, and models `wal : Nat → Record` structs instead of LBA byte sectors;
     - `BorrowedTurn.parse` hardcodes strictly 2-digit `10..99`-byte HTTP bodies;
     - `SddfOwnership.lean:99` writes `| .dev _ => true` (skipping `.dev` SMMU DMA checks!), and 5/6 files import `Obend.Tactic.Tooth` inside library modules.
   - **`O-A5` `SlottedEGraph.lean` (`154L`) & `SemanticCert.lean:455-542`**:
     - `SlottedEGraph.rebuildNode` (`:85-86`) leaves `e.slots` untouched (`{ e with id := rep e.id }`) — zero slot-bijection composition, zero redundant-slot shrinking (`0 * x = 0`), zero `shape` re-canonization (`x + y = y + x`), and `0` theorems on `insertCore` over `Core.Term`!
     - `SemanticCert.verifyWhyNotReceipt` bolts brute-force `allRulesSatisfiedExec` around `groundWhyNotProgram` and echoes `∃ p, groundWhyNotProgram ... = some p` into `WhyNotConclusion` instead of proving `matchBodyColt_eq_matchBody`!
   - **`O-A4` `Grove.lean` (`283L`) & `GroveEvaluation.lean` (`79L`)**:
     - `Vertex` (`leaf | app`) only exposes Grove ports on binary `.app` spines (leaving `lam`, `fix`, `prototype`, `record`, `case` opaque inside `.leaf`!), has zero translation to/from `Obend.Doc.Graph`, proves `DeleteModifyCover` only at 1 hop (`edit.port.1 = cut.1.target`), and `LiveRoot.demand` (`:57-65`) throws away the entire `r.program` whenever *any* detached cut exists!
