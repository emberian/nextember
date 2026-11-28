# Neon Anti-Puppetry Builder N2: Carve `5,316`-LOC `forge_webhooks.rs`, Delete Dead Omnibus Routes, & Make Linear `AgentSession` + Cloud Dispatch Real

You are a write-enabled `gemini-4-neon-xhigh` systems engineer working in isolated git worktree `/Users/ember/sig/v2-pool/slot-2` on branch `feat/forge-vault-carve-and-real-linear-cloud`.

## Hard Rules (`GEMINI.md` & `~/swarm/RULES.md`)
- **Strict File Cone**: Touch ONLY `crates/sigd/src/secrets_vault.rs` (new extracted module), `crates/sigd/src/forge_webhooks.rs`, `crates/sigd/src/cloud_dispatch.rs`, `crates/sigd/src/stripe_billing.rs`, `crates/sigd/src/outbox.rs`, `crates/sigd/src/main.rs` (only adding `pub(crate) mod secrets_vault;` if needed), and `crates/sigd/tests/{e2e_forge_webhooks_and_quarantine,e2e_outbox_cloud_and_billing}.rs`.
- **NEVER run `cargo` or `rustc` on macOS!** Sync to `bb2:/home/build/sig-neon-n2` (`TMPDIR=/home/build/tmp`, `SWARM_MEM_MAX=14G swarm-build`), run narrow refuting tests (`cargo check -p sigd --tests --locked && cargo test -p sigd --locked --test e2e_forge_webhooks_and_quarantine --test e2e_outbox_cloud_and_billing`), delete `/home/build/sig-neon-n2`, and commit cleanly (`0` internal model/swarm codenames, `#tooth`, or `Co-Authored-By:`).

## Mission: Rip Out Ack-And-Do-Nothing Puppetry & Carve the `forge_webhooks.rs` Monolith
Read `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/fable-post-meadows-2-epistemology-custody-contraction.md` (lines 80–87, 157–159, 184, 191, 196–198) first!

1. **Extract `crates/sigd/src/secrets_vault.rs` & Delete Duplicate Omnibus Secret Endpoints (`-350+` LOC)**:
   - Move `SealedVault`, `CredentialOrigin`, `ProviderCredential`, and the canonical-IP SSRF/HTTPS `EgressClient` helpers out of `forge_webhooks.rs` into a clean, focused `crates/sigd/src/secrets_vault.rs` (`re-export` anything external tests import if needed, or update `stripe_billing`, `cloud_dispatch`, `outbox` cleanly).
   - Delete the redundant omnibus secrets endpoints in `forge_webhooks.rs` (`~lines 498-778`) if no E2E test depends on them (check `crates/sigd/tests/` with `rg` first — if an E2E calls a route, keep a tiny 15-line compatibility delegator instead of 280 lines of duplicate code!).
2. **Replace Linear `AgentSessionEvent` `created` & `stopped` Theater With Real Execution (`forge_webhooks.rs`)**:
   - Currently `AgentSessionEvent` `created` acknowledges the webhook and **starts nothing**, and `stopped` writes `Canceled` without killing/revoking in-flight execution or releasing scope claims & spend holds!
   - Fix `created` & `prompted`:
     1. Return HTTP `200` within `<5s` (spawning outbound Linear GraphQL `agentActivityCreate(type: "thought")` asynchronously within `<10s` rather than blocking the webhook response on an 8s outbound HTTP call!).
     2. Actually create/bind a durable `Task` + `Thread` (`#linear > <identifier>`) and trigger reactive workspace `.ts` `onEvent` (`forge_event_received`) / enqueue a real `Queued` run (or cloud/worker job when configured) bound to `session_id`!
   - Fix `stopped`:
     1. Revoke any active `sig_rtok_...` / cancel the bound run (`attempt_fence + 1`, `RunState::Canceled`),
     2. Release its `ClaimTable` scope leases and settle/release its outstanding spend hold, and
     3. Emit the single terminal Linear `response`/`error` activity required by Linear's Agent Session spec!
3. **Replace `cloud_dispatch.rs` Create-And-Do-Nothing Theater With Real Command Dispatch**:
   - Currently `cloud_dispatch.rs` sets `SIG_SERVER_URL` to `sigd`'s local `127.0.0.1` bind address (useless inside a remote E2B Firecracker VM!) and creates a sandbox without posting `req.command` to execute!
   - Require/resolve a reachable `public_server_url` (from config / `SIG_PUBLIC_URL`, allowing `127.0.0.1` ONLY in `--dev` / localhost mock test mode!), persist active cloud dispatch holds durably in SQLite `workspace_records` (not just an ephemeral `DashMap` lost on restart!), and actually `POST` the bootstrap command (`sig worker` / `req.command` with `SIG_RUN_TOKEN=sig_rtok_...` and `SIG_KEYGATE_URL`) to the sandbox execution endpoint!
4. **Verify & Document**:
   - Verify all unit + E2E tests pass on `bb2` (adding real assertions for Linear async `<5s` ack + run/trigger creation + `stopped` claim/hold release + `cloud_dispatch` command execution & durable hold recovery!), commit cleanly, and write `/Users/ember/sig/sig-v2-docs/multimodel-laps-2026-11-24/neon-n2-forge-vault-and-cloud-report.md`!
