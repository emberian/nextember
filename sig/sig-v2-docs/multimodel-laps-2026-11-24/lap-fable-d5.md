# Co-Owner Engineering Brief: `crates/sig-analyze` & `crates/sig-exec` (`priority_semaphore`, `cache_lease`)

You are an **empowered co-owner** auditing and rewriting shortcuts, regex theater, and concurrency/AST soundness bugs in place inside `/Users/ember/sig/v2-pool/slot-5` (currently on branch `w6/lap-fable-sig-analyze-shikka` off commit `8a9af03`).

Do NOT stop at a read-only review — read the code, hunt for every shortcut, unsound heuristic, or race condition, rewrite the implementations cleanly in place, add `#tooth` regression tests that would turn RED on the old code, and verify everything compiles clippy-clean and passes tests on `hbox`.

---

## Hard Operational & Ownership Rules (Read First!)

1. **Strict File Ownership Cone (Zero Collision With Sibling Merges):**
   You may edit **ONLY**:
   - `/Users/ember/sig/v2-pool/slot-5/Cargo.toml` and `/Users/ember/sig/v2-pool/slot-5/Cargo.lock` *(solely to add `sqlparser`)*
   - `/Users/ember/sig/v2-pool/slot-5/crates/sig-analyze/**`
   - `/Users/ember/sig/v2-pool/slot-5/crates/sig-exec/src/priority_semaphore.rs`
   - `/Users/ember/sig/v2-pool/slot-5/crates/sig-exec/src/cache_lease.rs`
   - `/Users/ember/sig/v2-pool/slot-5/crates/sig-exec/tests/tooth_shikka_primitives.rs`

   **DO NOT** touch `crates/sigd/**`, `crates/sig-cli/**`, `crates/sig-proto/**`, `crates/sig-store/**`, `packages/sdk/**`, or `apps/**`. Preserve existing public struct/function signatures in `sig-analyze` and `sig-exec` so downstream crates (`sigd`, `sig-cli`) continue compiling unchanged.

2. **NEVER Run `cargo` on the Local Mac!**
   - Make all source edits in `/Users/ember/sig/v2-pool/slot-5`. Leave **zero** local `target/` directory in `/Users/ember/sig/v2-pool/slot-5`.
   - For all `cargo` checks, clippy, lockfile updates, and tests, sync to `hbox:/othersys/lanes/sig-v2/d5-src` and run under `SWARM_MEM_MAX=8G swarm-build` with `CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5`:
     ```bash
     rsync -az --delete --exclude '.git' --exclude 'target' --exclude 'target-*' --exclude 'node_modules' \
       /Users/ember/sig/v2-pool/slot-5/ hbox:/othersys/lanes/sig-v2/d5-src/

     ssh hbox 'cd /othersys/lanes/sig-v2/d5-src && CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5 SWARM_MEM_MAX=8G swarm-build cargo clippy -p sig-analyze -p sig-exec --all-targets -- -D warnings'
     ssh hbox 'cd /othersys/lanes/sig-v2/d5-src && CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5 SWARM_MEM_MAX=8G swarm-build cargo test -p sig-analyze --test tooth_sig_analyze'
     ssh hbox 'cd /othersys/lanes/sig-v2/d5-src && CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5 SWARM_MEM_MAX=8G swarm-build cargo test -p sig-analyze --lib'
     ssh hbox 'cd /othersys/lanes/sig-v2/d5-src && CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5 SWARM_MEM_MAX=8G swarm-build cargo test -p sig-exec --test tooth_shikka_primitives'
     ssh hbox 'cd /othersys/lanes/sig-v2/d5-src && CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5 SWARM_MEM_MAX=8G swarm-build cargo test -p sig-exec --lib priority_semaphore'
     ssh hbox 'cd /othersys/lanes/sig-v2/d5-src && CARGO_TARGET_DIR=/othersys/lanes/sig-v2/target-d5 SWARM_MEM_MAX=8G swarm-build cargo test -p sig-exec --lib cache_lease'
     ```
   - After `Cargo.lock` updates on `hbox` for `sqlparser`, copy `hbox:/othersys/lanes/sig-v2/d5-src/Cargo.lock` back to `/Users/ember/sig/v2-pool/slot-5/Cargo.lock`!
   - Do **not** run `git commit`, `git stash`, or `git add -A` (leave your verified edits in `/Users/ember/sig/v2-pool/slot-5` for the coordinator to inspect and commit). Never use `pkill`, `killall`, or `kill -u`.

3. **Code Hygiene & `#![forbid(unsafe_code)]`:**
   - Keep `#![forbid(unsafe_code)]` intact in `crates/sig-analyze` and `crates/sig-exec`.
   - Never put internal model/swarm jargon (`stage2`, `wave`, `shard`, `trench`, `carbon`, `neon`, `hydrogen`, `opus`, `fable`, `codex`, `tokeman`, `lane`, `d5`, `w6`) in any identifiers, comments, or test names.

---

## Target 1: Replace Regex SQL Theater with Real `sqlparser` ASTs (`crates/sig-analyze/src/sql_privilege_pass.rs`)

Right now `crates/sig-analyze/src/sql_privilege_pass.rs` is 1,082 lines of `regex::Regex` (`create_fn_re`, `alter_fn_re`, `drop_fn_re`, `grant_fn_re`, `revoke_fn_re`, `table_ref_re`, `has_ws_id_predicate`, `peel_with_ctes`, `mask_parens_and_strings`). That implementation has severe soundness holes:
- **Overloaded PostgreSQL functions clobber each other:** `catalog` is keyed only by `(schema, fn_name)` and `split_function_targets` literally strips `(...)`! Defining `public.settle(uuid) SECURITY DEFINER` and `public.settle(uuid, bigint) SECURITY DEFINER`, then running `REVOKE ALL ON FUNCTION public.settle(uuid) FROM PUBLIC, anon, authenticated;`, falsely clears `public.settle(uuid, bigint)`!
- **Subqueries, `EXISTS`, derived tables, comma joins, and `OR` predicates bypass `SIG-TENANT-001`:** `mask_parens_and_strings` blanks out EVERYTHING inside `(...)`!
  - `SELECT EXISTS(SELECT 1 FROM facts WHERE fact_id = ?1)` (and `WHERE id IN (SELECT task_id FROM tasks)` or `FROM (SELECT * FROM tasks) sub`) is 100% invisible to the current pass!
  - Comma joins (`FROM runs r, tasks t WHERE r.ws_id = ?1`) miss `tasks t` because `table_ref_re` only matches `FROM|UPDATE|JOIN`!
  - Disjunctive bypass (`SELECT * FROM tasks WHERE ws_id = ?1 OR task_id = ?2`) falsely passes `has_ws_id_predicate` even though the `OR` branch leaks cross-tenant rows!
  - Parenthesized valid predicates (`SELECT * FROM tasks WHERE (ws_id = ?1 AND state = 'todo')`) get blanked out by `mask_parens_and_strings` and falsely fail!

### Required Rewrite:
1. Add `sqlparser = "0.64"` (or latest `0.54+` on crates.io, `#![forbid(unsafe_code)]` compatible; enable `visitor` feature if helpful!) to workspace `Cargo.toml` and `crates/sig-analyze/Cargo.toml`. Remove `regex::Regex` from `sql_privilege_pass.rs` completely (if `regex` is still used by `surface_pass.rs` or no longer needed anywhere in `sig-analyze`, keep `Cargo.toml` tidy).
2. **`SIG-SEC-001` over `sqlparser` (`PostgreSqlDialect` / `Tokenizer`):**
   - Parse `.sql` migration statements with `sqlparser::parser::Parser` (`PostgreSqlDialect`). Check exact `sqlparser::ast::Statement` variants in `0.64` (`Statement::CreateFunction`, `Statement::AlterFunction` / `Statement::Drop`, `Statement::Grant`, `Statement::Revoke`, `Statement::AlterDefaultPrivileges` — if any specific Postgres DDL statement such as `ALTER DEFAULT PRIVILEGES` or `ALTER FUNCTION ... SECURITY DEFINER` is not yet modeled as a full `Statement` variant in `sqlparser 0.64`, parse it via `sqlparser::tokenizer::Tokenizer` token streams with `PostgreSqlDialect`, NEVER regexes!).
   - Key the function catalog by **canonical `(schema, fn_name, Vec<String>)`** where the 3rd element is the normalized tuple of PostgreSQL **input** parameter types (`IN`, `INOUT`, `VARIADIC` — excluding `OUT` and `TABLE(...)` return columns per PostgreSQL `pg_proc` identity semantics!).
   - Canonicalize PostgreSQL type aliases via `sqlparser::ast::DataType` (e.g., `int`/`int4` -> `integer`, `int8` -> `bigint`, `int2` -> `smallint`, `bool` -> `boolean`, `float8` -> `double precision`, `float4` -> `real`, `decimal` -> `numeric`, `varchar` -> `character varying`, `char` -> `character`, `timestamptz` -> `timestamp with time zone`, `timetz` -> `time with time zone`, `serial` -> `integer`, `bigserial` -> `bigint`, stripping schema prefix `pg_catalog.uuid` -> `uuid`, handling arrays `uuid[]`).
   - Handle:
     - `ALTER DEFAULT PRIVILEGES [FOR ROLE/USER ...] [IN SCHEMA s] GRANT/REVOKE EXECUTE/ALL [PRIVILEGES] ON FUNCTIONS TO/FROM ...`
     - `CREATE [OR REPLACE] FUNCTION ...` (preserving existing `exec_roles` on `OR REPLACE` when the exact `(schema, name, arg_types)` overload already exists; initializing from `default_exec_by_schema` on first creation; evaluating `SECURITY DEFINER` vs `SECURITY INVOKER` from real parsed function options, never matching text inside the `$body$` string!).
     - `ALTER FUNCTION name[(args)] SECURITY DEFINER | SECURITY INVOKER` (matching exact `(schema, name, arg_types)` when args are given, or the unique `(schema, name, _)` entry when omitted and unambiguous per PostgreSQL rules).
     - `DROP FUNCTION [IF EXISTS] name[(args)], ...`
     - `GRANT` / `REVOKE` `[GRANT OPTION FOR] {EXECUTE | ALL [PRIVILEGES]} ON FUNCTION target1, target2, ... TO/FROM roles` (note: `REVOKE GRANT OPTION FOR EXECUTE ...` only revokes grant option in Postgres, NOT `EXECUTE` itself — verify you don't let `REVOKE GRANT OPTION FOR EXECUTE` masquerade as revoking `EXECUTE`!) and `ON ALL FUNCTIONS IN SCHEMA s1, s2, ...`.
     - Preserve the `-- sig-analyze: allow-security-definer` preceding-comment pragma and accurate 1-based line numbers on `AnalysisDiagnostic`.
3. **`SIG-TENANT-001` over `sqlparser` ASTs (`PostgreSqlDialect` / `SQLiteDialect` / `GenericDialect`):**
   - Note that `crates/sig-store/src/*.rs` uses SQLite dialect features (`?1`, `?2` numbered placeholders, `IS` operator as in `r.repo_id IS t.repo_id`), while `.sql` / Postgres code may use `$1`, `::uuid`, `DELETE ... USING`, `UPDATE ... FROM`. Parse DML statements by trying `SQLiteDialect` / `PostgreSqlDialect` / `GenericDialect` into `Vec<sqlparser::ast::Statement>`.
   - Also replace `is_after_cfg_test` (which naively skipped everything after the first `#[cfg(test)]` regex match in a `.rs` file) with proper Rust lexical token/brace-span skipping of `#[cfg(test)]` items/modules!
   - Walk the full AST recursively across:
     - `Statement::Query(q)` (`q.with` CTEs in declaration order, tracking lexical CTE scope — both tenant-scoped CTEs and CTEs that do NOT touch tenant tables vs CTEs that touch tenant tables without scoping — and `q.body: SetExpr`)
     - `Statement::Update { table, assignments, from, selection, returning, .. }`
     - `Statement::Delete(del)` (`del.tables`, `del.from`, `del.using`, `del.selection`, `del.returning`)
     - `Statement::Insert(ins)` (recursively checking `ins.source` if `INSERT INTO ... SELECT ...` queries tenant tables, plus `ins.on` / `DO UPDATE WHERE ...` / `returning`)
     - `SetExpr::Select`, `SetExpr::SetOperation` (`UNION [ALL]`, `INTERSECT`, `EXCEPT` — checking both `left` and `right`), `SetExpr::Query`, `SetExpr::Table`, `SetExpr::Values` (any subqueries inside expressions)
     - `TableWithJoins`: `relation` (`TableFactor::Table`, `TableFactor::Derived { subquery, alias, .. }`, `TableFactor::NestedJoin`) AND all `joins` (including comma joins `JoinOperator::CrossJoin` / implicit comma joins, `Inner`, `LeftOuter`, `RightOuter`, `FullOuter`!).
       - Watch outer-join soundness: in `FROM runs r LEFT JOIN tasks t ON t.task_id = r.task_id WHERE r.ws_id = ?1`, `t` is the nullable side of a `LEFT JOIN` — `t.ws_id` MUST be constrained in the `LEFT JOIN`'s `ON` clause (or via equality `t.ws_id = r.ws_id` where `r.ws_id` is constrained, or in `WHERE` which turns it inner), otherwise `t` rows from OTHER workspaces with a colliding `task_id` join onto `r`! Conversely, in `FROM active_runs r LEFT JOIN tasks t ON t.ws_id = ?1 AND t.task_id = r.task_id`, `t.ws_id = ?1` IS in the `ON` clause (this exact query exists at `crates/sig-store/src/store.rs:2957`!). Also support transitive equality within conjunctive predicates: e.g. `WHERE r.ws_id = ?1 AND t.ws_id = r.ws_id` (or `ON t.ws_id = r.ws_id` when `r` is constrained)!
     - **Conjunctive (`AND`) vs Disjunctive (`OR`) predicate soundness:**
       - `WHERE (ws_id = ?1 AND state = 'open')` MUST pass (`Nested` parens unwrapped, `AND` combines constraints from both sides).
       - `WHERE (ws_id = ?1 AND slug = ?2) OR (ws_id = ?1 AND doc_id = ?2)` MUST pass (`OR` preserves only constraints guaranteed on **BOTH** branches!).
       - `WHERE ws_id = ?1 OR task_id = ?2` MUST **FAIL** (`OR` right branch does NOT constrain `ws_id`!).
     - Recursively walk ALL `Expr` nodes in `projection`, `selection` (`WHERE`), `join` constraints, `having`, `qualify`, `assignments`, `ORDER BY`, etc. for nested `Expr::Subquery`, `Expr::InSubquery`, and `Expr::Exists` (passing outer-scope correlated table aliases so correlated subqueries like `NOT EXISTS(SELECT 1 FROM active_runs r WHERE r.task_id = t.task_id)` or `EXISTS(SELECT 1 FROM tasks sub WHERE sub.ws_id = outer_t.ws_id ...)` work soundly!).
   - Verify that scanning `crates/sig-store/src` checks all real tenant queries (`>= 65` queries, including `SELECT EXISTS(SELECT 1 FROM facts WHERE ws_id=?1 AND fact_id=?2)` which the old regex missed!) with **0 false positives**, AND add `#tooth` tests in `crates/sig-analyze/tests/tooth_sig_analyze.rs` for:
     - Overloaded PostgreSQL `SECURITY DEFINER` functions + Postgres type aliases (`int8` vs `bigint`) + `REVOKE GRANT OPTION FOR EXECUTE` not clearing `EXECUTE`.
     - Subquery (`EXISTS` / `IN (SELECT ...)` / derived table `FROM (SELECT ...)`), comma-join (`FROM runs r, tasks t WHERE r.ws_id = ?1`), and disjunctive `OR` (`WHERE ws_id = ?1 OR task_id = ?2`) tenant-isolation leaks, plus parenthesized valid `WHERE (ws_id = ?1 AND ...)` passing!

---

## Target 2: Audit & Fix `crates/sig-analyze/src/semantic_cone.rs` & `surface_pass.rs`

Inspect every line of `semantic_cone.rs` and `surface_pass.rs` and fix all soundness/AST bugs in place:

1. **Barrel Re-Export & Namespace Cone Soundness (`semantic_cone.rs`):**
   - Trace what happens today when `deep.ts` exports `beta`, `barrel.ts` has `export * from './deep.js'` (or `export { beta } from './deep.js'`), and `consumer.ts` has `import * as B from './barrel.js'` (or `mid.ts` has `export * as ns from './barrel.js'` and `consumer.ts` imports `{ ns }` from `./mid.js`):
     - Today, `raw.star_reexports` adds **zero** edges to `forward_deps` / `reverse_deps`, and `("barrel.ts", "*")` has no dependency on re-exported symbols! Editing `deep.ts::beta` visits `("deep.ts", "beta")` and `("deep.ts", "*")`, completely missing `("barrel.ts", "*")`, `export * as ns from './barrel.js'`, and `import * as B from './barrel.js'`!
   - Trace cyclic `export * from` chains (`a.ts` `export * from './b.js'`, `b.ts` `export * from './a.js'` + `export * from './leaf.js'`) and diamond star re-exports in `resolve_export_origin` and `collect_star_exports`:
     - Verify `visited` in `resolve_export_origin` does not poison unexplored sibling paths in diamonds, and cyclic `export *` never hangs or drops reachable leaf exports.
     - Per ES262 `GetExportedNames` / `ResolveExport`, explicit local/named exports shadow `export *`, while two `export *` branches exporting the same name from *different* canonical origins are ambiguous (`export *` conflict).
   - Fix `visit_import_expression` (line 1477): `is_static_string_expr` accepts template literals with 0 expressions (``import(`./foo.js`)``), so it skips `SIG-DET-001`, but line 1477 only matches `Expression::StringLiteral` and drops the import dependency edge for static no-substitution template literals!

2. **`SIG-UI-001` Control-Flow Graph & JSX Component Checks (`semantic_cone.rs`):**
   - Look at line 1435: `let has_jsx_case = self.source[sw_src_start..sw_src_end].contains('<');` — a literal `.contains('<')` string hack where `if (x < 0)` inside a `switch` counts as JSX! Replace with real AST JSX tracking inside `SwitchCase`s!
   - Look at `has_reachable_cfg_implicit_return` (lines 1145-1169) and `switches_without_default` (line 1191):
     - Line 1158 `let Some(nid) = inst.node_id else { return true; };` scans `cfg.basic_blocks.iter()` across the **entire module**, so ANY `ImplicitReturn` anywhere in the file with `node_id == None` (such as module top-level end!) makes `has_reachable_cfg_implicit_return == true` for every component! Use `oxc_semantic` / `oxc_cfg` properly (check `semantic.nodes()` `cfg_id` for the function's AST node / traverse reachable blocks in that function's CFG subgraph!).
     - Line 1191 `if is_surface && (has_jsx_case || has_reachable_cfg_implicit_return)` fires a false-positive error `"CFG reaches implicit undefined on unhandled variant"` even when a `switch` without `default:` is immediately followed by `return <div>Fallback</div>;` (where the `switch` fallthrough reaches explicit JSX, NOT implicit `undefined`!).
     - Conversely, if a route/surface component has `if (props.ready) { return <div>Ready</div>; }` and simply falls off the end of the function with NO `else` and NO `switch`, CFG genuinely reaches `ImplicitReturn` (`undefined`) — catch that blank-void outlet bug too!
     - Also check `const MySurface = function(props) { ... }` (function expressions assigned to PascalCase `const`s) and `export default function WorkspaceSurface() ...`.

3. **Cross-Layer Surface Pass (`surface_pass.rs`):**
   - Audit `extract_axum_routes`, `find_matching_paren_rs`, and `verify_workspace_command_consumers` so commented-out `.route("/v1/...", ...)` lines (`//` or `/* ... */`) or braces/quotes inside Rust comments/raw strings cannot spoof routes or corrupt enum brace matching.
   - Ensure full-workspace self-analysis (`analyze_directory` on the repo root) continues to report `0` errors!

Add `#tooth` tests in `crates/sig-analyze/tests/tooth_sig_analyze.rs` covering:
- Cyclic `export * from` barrels terminating cleanly + `export * as ns` / `import * as ns` through barrel chains propagating `compute_symbol_impact_cone`.
- `SIG-UI-001` catching a surface component that falls off `if (ready) { return <div/>; }` into implicit `undefined`, AND NOT false-positiving on a `switch` with `x < 0` followed by `return <div>Fallback</div>;`.

---

## Target 3: Audit & Fix Concurrency / `flock` Semantics (`crates/sig-exec/src/priority_semaphore.rs` & `cache_lease.rs`)

Inspect every line of `priority_semaphore.rs` and `cache_lease.rs` with a systems microscope:

1. **`crates/sig-exec/src/priority_semaphore.rs`:**
   - **Panic-safe batch waking (`wake_all`):** When a multi-permit `PriorityPermit` (e.g. `permits = 4`) or large `AcquirePermit` drops, `state.dispatch()` may mark multiple waiters `granted = true`, deduct all their permits from `state.available`, take their `Waker`s, and return `Vec<Waker>`. In `wake_all`, if `waker_1.wake()` panics, `waker_2..waker_n` are currently dropped without being woken — leaving granted waiters permanently asleep with their permits leaked! Ensure a drop-guard wakes any remaining wakers even during unwinding.
   - **Audit `acquire_many`, tie-breaking, re-polling, and `Drop` cascades:**
     - Check what happens when a queued high-priority `acquire_many(3)` blocks two `acquire(1)` waiters (`available == 2`), and then `acquire_many(3)` is cancelled (`Drop`): both `acquire(1)` waiters must be granted and woken immediately.
     - Check what happens when a `granted == true` `acquire_many(3)` waiter is cancelled (`Drop`) BEFORE being polled while three `acquire(1)` waiters (at different priorities) are queued: all 3 permits must return to `available` and cascade in strict `(Reverse(priority), seq)` order to all 3 waiters!
     - Check `waiting_count()`: verify whether `granted == true` (already-dispatched, permits already deducted from `available`) entries in `state.waiters` distort `waiting_count()` vs `available_permits()`, and make the invariant crystal-clear and tested.
     - Check `AcquirePermit` re-polling with a new `Waker` (`will_wake` optimization vs `clone_from`) and behavior if polled before/after `granted = true`.

2. **`crates/sig-exec/src/cache_lease.rs`:**
   - **CRITICAL BUG — `is_owner_running()` steals `LOCK_EX` on `owner.lock`!**
     Look at lines 200-208:
     ```rust
     pub fn is_owner_running(&self) -> Result<bool, CacheLeaseError> {
         let (_path, file) = self.open_verified_lock_file(OWNER_LOCK_FILE)?;
         if file.try_lock_exclusive()? {
             let _ = file.unlock();
             Ok(false)
         } else {
             Ok(true)
         }
     }
     ```
     `is_owner_running()` claims `"Probes whether an owner supervisor currently holds owner.lock without stealing it"`, yet it acquires **`LOCK_EX`**! If a status check calls `is_owner_running()` concurrently with a supervisor calling `try_acquire_owner_lock()` (`LOCK_EX | LOCK_NB`), `is_owner_running()` steals `LOCK_EX` and causes the real supervisor to spuriously fail with `OwnerAlreadyRunning`!
     **How to fix cleanly:** Think about `LOCK_SH` vs `LOCK_EX` asymmetry!
     - If `OwnerGuard` (`try_acquire_owner_lock`) holds **`LOCK_EX`** on `owner.lock`? Wait: both `LOCK_SH` and `LOCK_EX` conflict with `LOCK_EX`!
     - Wait: what if `OwnerGuard` holds **`LOCK_EX`** on `owner.lock` AND `try_acquire_owner_lock` / `is_owner_running` serialize their probe/acquire under `startup.lock`? NO — if `OwnerGuard` only holds `startup.lock` during acquisition, wait: if BOTH `try_acquire_owner_lock()` and `is_owner_running()` briefly acquire `startup.lock` (`LOCK_EX` blocking) around the `try_lock_exclusive()` (+ immediate `unlock()` in `is_owner_running`), then `is_owner_running()` and `try_acquire_owner_lock()` can **NEVER** race each other, while a crashed owner still releases `owner.lock` (and `startup.lock`) via kernel fd close!
     - OR even better: think whether `OwnerGuard` holding `LOCK_EX` + `startup.lock` serialization has any downside when another process holds `startup.lock` during bootstrap (`is_owner_running` waits microseconds for bootstrap). Analyze carefully and make `is_owner_running()` + concurrent `try_acquire_owner_lock()` 100% race-free under multi-threaded stress!
   - **CRITICAL BUG — Open-vs-Lock Inode Split-Brain (`unlink` / replace while blocked on `flock`):**
     In `open_verified_lock_file` + `lock_shared()` / `lock_exclusive()`, a process opens `leases.lock` (inode A, `nlink == 1`), verifies `fstat` BEFORE locking, and then blocks in `file.lock_shared()`. If `leases.lock` is unlinked or replaced while the process is blocked waiting for `flock`, `lock_shared()` succeeds on **unlinked phantom inode A (`nlink == 0`)**, while a new process opens and `LOCK_EX`s **inode B** for GC — causing split-brain CAS corruption!
     - Fix: After acquiring any lock (`lock_shared`, `lock_exclusive`, `try_lock_exclusive`), re-verify on Unix via `fstat(fd)` + `lstat(&path)` that:
       1. `fd` still has `nlink == 1` and `mode & 0o077 == 0`, AND
       2. `(fd_meta.dev(), fd_meta.ino()) == (path_lstat.dev(), path_lstat.ino())`!
       If the directory entry was unlinked/replaced between `open` and lock acquisition, unlock/close and retry (bounded, e.g. up to 4 retries before returning `CacheLeaseError::UnsafeLockFile`)!
   - **Symlink TOCTOU in `CacheLeaseDir::open`:**
     Lines 71-86 call `fs::symlink_metadata(&state_dir)` and then `fs::set_permissions(&state_dir, 0o700)` (`chmod` by path, which follows symlinks if swapped between `lstat` and `chmod`!). On Unix, open `state_dir` with `O_RDONLY | O_DIRECTORY | O_NOFOLLOW`, verify `dir_file.metadata()` (`fstat`) is a directory, and tighten permissions via `dir_file.set_permissions(...)` (`fchmod` on the fd)!
   - Audit `Drop` implementations and any other `fs4` / `flock` descriptor subtleties.

Add `#tooth` regression tests in `crates/sig-exec/tests/tooth_shikka_primitives.rs` proving:
1. Multi-threaded stress test hammering `is_owner_running()` concurrently with `try_acquire_owner_lock()` + `drop(owner)` across threads — `try_acquire_owner_lock()` NEVER spuriously fails with `OwnerAlreadyRunning` when no `OwnerGuard` exists!
2. Post-open / pre-lock unlinked lock file detection (e.g., Thread A holds `GcEvictGuard` (`LOCK_EX`) on `leases.lock`, Thread B blocks in `acquire_activity_lease()`, `leases.lock` is unlinked while Thread B is blocked, Thread A drops `GcEvictGuard` -> Thread B detects `nlink == 0` / inode mismatch on wakeup, retries onto the fresh `leases.lock` inode, and properly blocks a subsequent `try_acquire_gc_gate()`!).
3. `PrioritySemaphore` multi-permit (`acquire_many`) granted-drop cascade waking multiple smaller waiters in priority order, plus panic-safe batch waking when an earlier waker panics!

---

## Final Deliverable Summary

Once all `hbox` clippy + test commands pass with `0` warnings and `0` local `target/` artifacts in `/Users/ember/sig/v2-pool/slot-5` (and `Cargo.lock` synced back from `hbox` to `/Users/ember/sig/v2-pool/slot-5/Cargo.lock`), output a crisp engineering report listing every shortcut, soundness bug, and race condition you found and fixed across all files, along with exact test counts and `hbox` verification outputs.
