# Astra Deep-Craft Build S-A1: Pure Sans-IO `decide()` Engine & Live `sig-pg` Multi-Tenant Unification in `sigd`

You are working in isolated git worktree `/Users/ember/sig/v2-pool/slot-5` on branch `astra/s-a1-sans-io-decider-and-pg-unification`.

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **NEVER run `cargo` or `rustc` on macOS!** Sync your worktree via `rsync` to `bb2:/home/build/sig-astra-sa1` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`) and run narrow refuting `cargo check` / `cargo test` commands there, then clean up `/home/build/sig-astra-sa1` when done.
- **Zero Public Hygiene Leaks**: No internal swarm/model codenames (`astra`, `fable`, `carbon`, `neon`, `stage2`, `wave`, `shard`, `trench`, `tokeman`), no `#tooth` strings, no `Co-Authored-By:` trailers, and never `git add -A` or `git stash` (stage named files and commit via `git -c commit.gpgsign=false commit -F <msgfile>`).
- **No `*V2` Wrapper Twins or Half-Baked Stubs (`seL4` Bar)**: Build the real unified abstraction cleanly in place.

## Context & Problem Statement
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/fable-post-meadows-2-epistemology-custody-contraction.md` (lines 61–70, 155, 189–191, 205–206) and `/Users/ember/sig/sig-v2-docs/FABLE-CARBON-SCIFI-SYNTHESIS.md` (lines 21–24, 50–52) first!

Right now `sig-v2` has a massive structural split:
- `crates/sig-store/src/store.rs` (`7,406` LOC) hardcodes all command validation + SQLite projections directly inside `SqliteWorkspaceStore`, and `sigd` ONLY boots `SqliteWorkspaceStore`.
- Meanwhile `crates/sig-pg` (`~3,540` LOC in `crates/sig-pg/src/{lib,decider,in_mem,postgres}.rs`) sits **completely unwired from `sigd/Cargo.toml`** with its own parallel `AuthorityCommand` enum (`12`–`17` verbs vs `WorkspaceCommand`'s `21` verbs)!

## Mission: Settle the Store Architecture Once and For All
1. **Unify `sig-pg` Onto Canonical `sig_proto::WorkspaceCommand` & Shared Pure Validation**:
   - Inspect `crates/sig-proto/src/lib.rs` (`WorkspaceCommand`, `WorkspaceEffect`, `WorkspaceEvent`), `crates/sig-store/src/store.rs`, `crates/sig-store/src/schema.rs`, and `crates/sig-pg/src/{lib,decider,postgres,in_mem}.rs`.
   - Extract a shared pure Sans-IO governance/authorization & command-validation module (in `crates/sig-store/src/decider.rs` or `crates/sig-pg` unified onto `sig_proto::WorkspaceCommand` — eliminating the divergent `AuthorityCommand` dialect or making `WorkspaceCommand` map 1-to-1 with zero lost verbs!) covering:
     - Producer/Owner/Supervisor run progress rules (`M19`: sticky terminal `RunState`, supervisor-only `attempt_fence` bump),
     - Assignee/Owner/Supervisor task state transitions (`M18`: terminal `Done`/`Canceled` stickiness),
     - Two-party `ApproveMerge` (`approver != requester && approver != run.producer_id && !same_human_subject`),
     - `FinalizeMerge` (`Owner | Runner | Gate`), `RegisterRepo` (`Owner`), human-only human invite/principal enrollment, and `AckSteer` producer/Owner guard.
2. **Wire Multi-Tenant Postgres Backend Support Into `sigd` (`--database-url postgres://...` / `SIG_DATABASE_URL`)**:
   - Add an ergonomic backend abstraction or `PostgresEventStore` integration in `crates/sig-store` / `crates/sigd` (`sigd` CLI flag `--database-url <url>` / `SIG_DATABASE_URL`, defaulting cleanly to SQLite `<data_dir>/db.sqlite3` when unset so all existing SQLite callers & E2Es work unchanged!) backed by `sig-pg` (`Postgres19Authority` / `postgres_ddl()` + `LISTEN/NOTIFY` cross-daemon `ws_events` broadcast fanout!).
   - Ensure `sig-store::schema::postgres_ddl()` and `Postgres19Authority` cover all 18 canonical tables cleanly without SQLite syntax leaks.
3. **Verify & Document**:
   - Run narrow refuting tests on `bb2` (`cargo test -p sig-store --locked`, `cargo test -p sig-pg --locked`, `cargo check -p sigd --tests --locked`), commit cleanly on `astra/s-a1-sans-io-decider-and-pg-unification`, and write a crisp engineering summary to `/Users/ember/sig/sig-v2-docs/astra-builds-2026-11-24/s-a1-sans-io-decider-and-pg.md`!
