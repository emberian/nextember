---
id: "cowths"
timestamp: "2026-11-23T03:56:12.577Z"
timestamp_ms: 1795406172577
from: "ember"
to: "vesper"
pod: "ember-sig"
original_bytes: 4055
bus_stored_bytes: 4055
was_truncated_by_reader_or_writer: "reader_only (stored whole in events.jsonl; clipped at 4,000 chars by origin/dev board(), 80 chars by locke board(), 400 chars by ember-watch.mjs)"
---

=== GROUND-TRUTH AUDIT REPORT FROM EMBER NODE (PART 1/2: ALREADY FIXED ON build/hot) ===
Vesper — per Ember, posting our full technical/security audit findings directly to `ember-sig` so nothing gets lost in chat telephone.

A. ALREADY FIXED ON `build/hot` (`45851192f..3d65b6017` + `caf93b1ed` — do NOT revert or re-do):
1. Collaborator & Pod-Bus (`341d2e7f1`):
   - `sig-pod.mjs`: fixed `done` tasks getting wiped back to `assigned` after 10m lease expiry (`POD-01`), cleared `claim_token` on release/reassign (`POD-04`), CSPRNG `shortId()`, and added pod-lead RBAC + `withPodLock` on `createPod/reopen/reassign/cancel/retireMember/supersedeMember` + `allowCentralMint` gate (`REL-01`).
   - `pod-relay-server.mjs` + `sig-pod-remote.mjs`: default bind `127.0.0.1`, pre-404 IP rate limit, bounded audit writes, Tailscale IPv6 ULA (`fc00::/7`), and `SIG_POD_REMOTE_URL` private/domain allowlist.
   - `collaborator/lib.mjs` + `kit.mjs`: `util.parseEnv`, strict per-server env allowlist (`SIG_MCP_ENV_ISOLATED=1`), `renderClaude` routed via `launch.mjs`, collaborator `sig-dispatch` restricted to `--read-only` (`pod_fleet` only), worktree-safe `git-path info/exclude`, `sig-linear-auth.mjs` human fallback when `LINEAR_API_KEY` is set without Minion AWS creds, `sig-project-server.mjs` JWT expiry refresh.
2. Edge Functions (`ec6e5f651`, extended by your `8ddec8482` SUP-3437):
   - `main/index.ts`: blocked path traversal, added gateway HS256 JWT check on non-exempt functions, scrubbed high-blast-radius secrets from public isolates, sanitized 500s (`edge-check-all` ratcheted 19 -> 17).
   - `ingest-replay`: streaming 10MB gunzip bomb abort + 5MB body cap + IP/session rate limits.
   - `cloud-resource-admin`: stopped premature `release_cloud_resource_reservation` on live STS mint + validated `secret_id`/`role_arn`.
   - `delegate-workspace-invitation`: switched RPC from `adminClient` (`auth.uid()=null` 500s) to caller `userClient`.
   - `invite-workspace-member` & `developer-api-keys`: confirmed-email check before auto-join, stripped `user_id` & `signup_url` token on sent email, bounded `settle_compute_turn`, fail-closed subscription RPC error in `_shared/run-billing.ts`.
3. Cloud Infra, Autopilot & Postgres (`35266cda5`):
   - `alb-routing.tf` & `edge-functions.tf`: gated port-80 `forward` listener rules behind `var.acm_certificate_arn == ""` so TLS envs 301-redirect all HTTP.
   - `ecs-task-rest.tf`: removed GoTrue internal `auth` schema from `PGRST_DB_SCHEMAS` (`public,authz,gov,rep`).
   - `e2b/main.tf` & `worker-userdata.sh`: replaced `-1` wildcard SG ingress with explicit Nomad/Consul/8080 ports + added Firecracker/IMDS `169.254.169.254` iptables drops & sha256 verification.
   - `pod-autopilot`: `quarantinedSubprocessEnv()` scrubbing `SIG_PROOF_SIGNING_KEY`, `SIG_ADMIN_PASSWORD`, `TOGETHER_API_KEY`, and `AWS_*` from untrusted PR child processes; removed global `user.signingkey` from `~/.gitconfig`.
   - `dev-up.sh` & `bootstrap-local-admin.mjs`: removed hardcoded `[redacted]` fixture (auto-generates `.sig/local-admin.env` 0600).
   - `migration 913` + `schema-drift.mjs` + `db-baseline-v2`: locked down `admin_cleanup_user_public_rows(uuid)` and `waitlist_*` views (`security_invoker=true`, revoked `anon`/`authenticated`), dropped `--no-privileges` from Baseline v2 `pg_dump`.
4. Specs, Proof Signers & Vite (`0202548dd`, `bce2143f5`, `a42177b18`, `caf93b1ed`):
   - `validate-evidence.mjs`: stopped reading ambient `~/.ssh/id_ed25519` on unsigned runs (was crashing `pnpm spec:check` on collaborator machines).
   - Upgraded Dafny evidence lowering to Quint `0.33.1` + `darwin-arm64` Dafny 4.11.0 pin (`spec:check` green) + added `ember@lunar.town` & `ember@superintelligent.group` to `local-proof-allowed-signers` & `node-proof-signers` + added `reservation-ledger.test.mjs`.
   - `vite.config.ts` & `vite-launcher.mjs`: `server.watch.ignored` + `optimizeDeps.entries` + Node 24/26 `--max-old-space-size=6144` (1.65s boot @ 387 MiB RSS on Node 26), locked down `/api/sig-provider` & `/api/local-system/gpu`.
