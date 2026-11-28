# Astra Deep-Craft Build S-A3: Read-Allowlist macOS Seatbelt, Netns UDS `SandboxSpec::with_gateway` + `UnifiedBroker` Wiring, & Supervisor-Outside `TraceIr` (`P0-5`, `P0-7`)

You are working in isolated git worktree `/Users/ember/sig/v2-pool/slot-10` on branch `astra/s-a3-allowlist-seatbelt-uds-gateway-and-strace-outside`.

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **NEVER run `cargo` or `rustc` on macOS!** Sync via `rsync` to `bb2:/home/build/sig-astra-sa3` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`), run narrow refuting checks/tests on Linux `bb2` (which has real `bwrap` and `strace`!), and delete `/home/build/sig-astra-sa3` when done.
- **Zero Public Hygiene Leaks**: No internal swarm/model codenames, no `#tooth` strings, no `Co-Authored-By:` trailers, never `git add -A` or `git stash`.

## Context & Problem Statement
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/fable-post-meadows-2-epistemology-custody-contraction.md` (lines 42–58, 90–98, 149–151, 183–187) first!

Fable Lap 2 exposed five deep sandbox & custody gaps where the primitives existed only in unit tests or failed open:
1. **P0-5 (`crates/sig-exec/src/sandbox.rs:935-955`)**: `MacSeatbeltDriver` uses `(allow file-read*)` minus a fragile deny list, `(allow process* signal ... mach* ipc*)` (allowing a guest to `SIGKILL` `sigd`!), and `(allow network-outbound (remote unix-socket))` with no path filter (allowing `SSH_AUTH_SOCK` key signing!).
2. **P0-7 (`crates/sig-cli/src/worker.rs:570-618`)**: `strace` runs *inside* the untrusted sandbox writing its trace log into payload-writable `tmp_dir` — a malicious test script can overwrite the `strace` log to forge a `"complete trace, exit 0"` `TraceIr` cache entry that replays green forever without executing!
3. **Silent `LocalWrap` Unsandboxed Fallback (`crates/sigd/src/sandbox.rs:235-268`)**: When `bwrap` / `sandbox-exec` probe fails, `sigd` silently falls back to `LocalWrapDriver` (ignoring network, memory, and read denials!).
4. **Unwired `SandboxSpec::with_gateway` & `UnifiedBroker` (`gateway.rs` + `publish_keygate_api.rs` + `step_runner.rs`)**: `kg.sock` UDS and `UnifiedBroker` run tranches have zero non-test callers, `gateway.rs` and `publish_keygate_api.rs` duplicate ~400 LOC of LLM proxy code, `gateway.rs:814` `reconcile_unknown_liability` has no caller/endpoint, `publish_keygate_api.rs:773` mints no upstream path allowlist (exposing `/v1/files` & `/v1/fine_tuning`), and `gateway.rs:1076-1120` has a `bind`-then-`chmod` race window on `kg.sock`!

## Mission
1. **Invert `MacSeatbeltDriver` (`crates/sig-exec/src/sandbox.rs`) to a Strict Read Allowlist & Scoped Signals/Sockets**:
   - Replace `(allow file-read*)` with explicit read allowlists (OS system roots `/System`, `/usr`, `/bin`, `/sbin`, `/Library`, `/opt/homebrew`, `/nix`, `/private/etc`, `/dev`, toolchain dirs, the run's isolated `worktree` & `scratch_tmp`, and explicitly passed `extra_read_roots`), denying `$HOME` and `<data_dir>` wholesale by default!
   - Restrict `(allow signal (target same-sandbox))`, scope `mach-lookup` to minimal Darwin system services, and restrict `(allow network-outbound (remote unix-socket (path-literal "<kg.sock>")))` ONLY when `gateway_uds_path` is configured!
   - Refuse silent `LocalWrap` fallback unless explicitly running in `--dev` with `SIG_ALLOW_UNSANDBOXED_FALLBACK=1` (and NEVER mint `OriginTrust::VerifiedSandbox` on `LocalWrap` or `MacSeatbelt`!).
2. **Close `P0-7` `TraceIr` Forgery (`crates/sig-cli/src/worker.rs` + `crates/sig-exec/src/trace_ir.rs`)**:
   - Run `strace -f -e trace=%file -o <supervisor_run_dir>/trace.log` **outside** the inner writable payload directory (or write the trace via an unlinked/supervisor-owned pipe/dir unreadable & unwritable by the untrusted test process) so the payload can NEVER forge or truncate its own `TraceIr` log! Add a real adversarial test where a payload attempts to tamper with `/tmp/*trace*` and fails to poison `find_reusable`!
3. **Wire `SandboxSpec::with_gateway` UDS Bridge + `UnifiedBroker` + Keygate Hardening (`gateway.rs`, `publish_keygate_api.rs`, `step_runner.rs`)**:
   - Fix `kg.sock` UDS creation (`0700` parent directory created *before* `UnixListener::bind`, safe stale-socket check) so there is zero `bind`-then-`chmod` window!
   - Wire `SandboxSpec::with_gateway` + `UnifiedBroker` run tranches into `step_runner.rs` when `LinuxBwrap` + `kg.sock` is active, enforce an explicit upstream inference path allowlist (`/v1/messages`, `/v1/chat/completions`, `/v1/responses`, `/v1/embeddings` — blocking `/v1/files`, `/v1/batches`, `/v1/fine_tuning`!), ignore `x-sig-run-id` header spoofing when a macaroon caveat is present, fix `settle_hold` atomicity (`gateway.rs:709-764`), and expose an Owner `POST /v1/w/{ws}/keygate/reconcile-liability` endpoint calling `reconcile_unknown_liability`!
4. **Verify & Document**:
   - Run narrow `bb2` tests (`cargo test -p sig-exec --locked`, `cargo test -p sig-cli --bin sig --locked -- worker`, `cargo test -p sigd --locked -- keygate`), commit cleanly, and write `/Users/ember/sig/sig-v2-docs/astra-builds-2026-11-24/s-a3-sandbox-allowlist-uds-gateway-and-traceir.md`!
