# Sandbox custody, worker traces, and metered inference

Implementation commit `85d00a4d70d967a2420bc07104f6ff42635c4c2e`.

## Filesystem and process isolation

Seatbelt starts from `deny default`. The profile permits system and toolchain reads, the selected checkout, scratch directory, and supervisor-selected inputs. It excludes `/System/Volumes` from the system grant because that subtree contains mounted user data. The daemon passes its entire state directory as a protected root. Each job gets its own worktree and scratch exception. The supervisor directory remains private. Signal permission is limited to processes in the same sandbox. The permitted Mach service is `com.apple.system.logger`. Unix-socket access requires the configured literal pathname. The existing explicitly configured TCP loopback gateway remains available to callers that select it.

The daemon startup probe runs a process through the driver. A failed probe permits LocalWrap only with both `--dev` and `SIG_ALLOW_UNSANDBOXED_FALLBACK=1`. Seatbelt and LocalWrap issue peer-attested results. Repository multiverse sweeps now use the detected driver's trust classification.

## Trace evidence

The Linux worker runs host strace around bwrap. The default tracer is `/usr/bin/strace`. An operator can set `SIG_STRACE` to an absolute path protected from guest writes. The supervisor reads `trace.log` from a fresh private directory outside both guest bind mounts. It follows children, translates PID namespace annotations, separates bwrap setup from the payload, and verifies that the observed shell exit matches the runner result. Missing, oversized, malformed, or incomplete evidence cannot populate the cache. A successful confined trace probe gates lookup as well as recording. The cache key changed so records produced by the previous worker are cold misses.

The regression writes to visible trace-named files in guest `/tmp`, verifies that a decoy changes, then reads a repository input. It checks an actual reuse hit before changing the input and an actual miss afterward.

## Inference and spend

Managed Linux provider steps start the SDK harness and a loopback HTTP relay in the same private network namespace. The relay forwards to the single socket mounted at `/run/sig/kg.sock`. The supervisor supplies prompt input, a read-only steer feed when applicable, and a macaroon bound to the workspace, grant, and run. A signed caveat requires a live broker lease. The workspace retains the provider key. Managed-step budget enforcement uses the gateway bill, including provider overage. Harness-reported token counts remain available as telemetry. Custom and unproxied harnesses retain their existing launch path.

The Unix listener requires a daemon-owned mode-0700 parent before binding. It verifies peer UID, serializes publishers, and checks that an old socket refuses connections before unlinking it. Shutdown compares device and inode before removing its socket. Data directories too long for a Unix socket address use a short private directory while retaining their publisher lock in daemon state.

HTTP, loopback, and Unix requests share inference dispatch, pricing, and streaming. The gateway accepts POST on exactly four inference paths. They are `/v1/messages`, `/v1/chat/completions`, `/v1/responses`, and `/v1/embeddings`. Enforcement covers previously issued tokens. New grants carry the same exact-path restriction. A signed run ID controls attribution. The gateway disables upstream redirects and strips redirect locations before returning the response to the SDK.

Settlement stages transitions against the affected run, grant, and scope accounts before retiring the hold. The workspace charge and grant receipt share one SQLite transaction. A storage failure leaves the reservation available for reconciliation. Streaming clients receive a terminal success event only after settlement commits. A workspace Owner can POST a hold UUID and a nonnegative verified cost to `/v1/w/{ws}/keygate/reconcile-liability`, using the JSON fields `hold_id` and `verified_actual_nd`. Reconciliation verifies the workspace journal, commits the grant receipt and workspace totals together, and supports identical retries after restart.

## Verification

- On macOS, native `sandbox-exec` exercised a writable checkout and scratch directory, an explicit read-only fixture, denial of home and sibling-state reads, denial of supervisor writes, signal isolation, and both configured and unconfigured socket access. The Linux test suite also checked the generated profile. The macOS Rust test is included for a macOS build host.
- On Linux, `bb2` ran bwrap 0.12.0 and Debian strace 6.13. The tracer was extracted into the task directory. The test environment required actual bwrap and tracing. A delegated cgroup enabled the memory, CPU, and PID controllers with a 14 GiB memory limit.
- A separate daemon startup check used an unavailable bwrap executable. Production refused startup with the opt-in absent or set. Development refused startup with the opt-in absent and started with LocalWrap when it equaled `1`.
- A campaign submitted through the public HTTP endpoint imported a fixture repository, ran an SDK harness under bwrap, reached the sealed mock provider through the socket, and completed review. The host loopback probe failed inside the guest. The provider received exactly one request. The campaign and workspace both recorded 3,150,000 nd despite the harness reporting one million output tokens.
- With SQLite configured to reject settlement writes, the buffered request returned HTTP 500 and the streaming request delivered an error without a terminal success marker. Both full 250,000 nd holds remained outstanding. After two Owner reconciliations at 100,000 nd each, the workspace and grant agreed on 200,000 nd settled and zero outstanding. A separate restart test checked workspace isolation and idempotent retry.

| Final check on `bb2` | Passed |
| --- | ---: |
| `cargo test -p sig-exec --locked` | 74 |
| `cargo test -p sig-cli --bin sig --locked -- worker` | 3 |
| `cargo test -p sigd --locked -- keygate` | 9 |
| Daemon fallback opt-in matrix | 1 |

All four commands exited successfully with zero ignored tests. The 5.4 GiB task directory at `/home/build/sig-astra-sa3` was removed after verifying no task process remained. Its absence was confirmed.
