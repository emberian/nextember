# One workspace decision engine for SQLite and PostgreSQL

Commit `bdfe4e970117`, 24 November 2026.

The daemon defaults to the existing SQLite file. Passing `--database-url` or setting `SIG_DATABASE_URL` selects PostgreSQL for workspace state, event history, records, and blobs. Separate daemon data directories can serve the same committed workspace. See the PostgreSQL section in `README.md` for installation and runtime roles.

## Command and transaction boundaries

- `sig_store::decider::decide` evaluates all 21 `sig_proto::WorkspaceCommand` variants from a tenant-local view, the actor, sequence, time, and verified envelope digest when required. It returns event metadata and canonical `WorkspaceEffect` values. Citation-free chat and document edits load indexed inputs. Visibility-restricted and cross-entity decisions load the full workspace view.
- SQLite takes an immediate write transaction. PostgreSQL binds the tenant role and workspace, then locks its workspace row before reading decision inputs. Request digest replay, sequence advancement, signing, event insertion, relational projection, and callback records share the transaction. The two database adapters use the same effect-to-row mapping.
- `sig-pg` accepts canonical command requests. Enrollment, revocation, and publication retain explicit administrative entry points. Existing PostgreSQL principal-enrollment events decode to public principal effects. Per-thread message numbering is preserved for existing thread cursors and fork cuts.
- Run progress requires the producer, owner, or assigned supervisor. A fence advance requires supervision and exactly one increment. Terminal run states are sticky. Task state changes require the live assignee, owner, or supervisor. Only the owner can reopen a terminal task. Steer acknowledgments require the run producer or owner, including before MCP advances its shared cursor.
- Merge approval checks the issuer, human requester, and run producer by ID and subject. Landing and publication recheck the parties. Finalization requires Owner, Runner, or Gate. Repository registration requires Owner. Human-capable invitations and human enrollment require a human owner, including redemption of legacy invitations.

## PostgreSQL operation

The schema installer serializes concurrent startup. A provisioned runtime login can use the tenant and directory roles without table ownership. Forced row security covers the canonical workspace relations and the additional workspace-scoped blob table. The directory resolves opaque credentials and workspace IDs. PostgreSQL authentication rereads revocation state on use.

An event insertion emits a transactional notification on `ws_events`. Each daemon reads the authoritative event log after its last delivered sequence. On listener reconnect it reconciles its cursors. Remote document and blob reads use verified database bytes. Search catches up from the workspace log.

Hosted Git repositories, custody keys, streaming files, and several execution and spending controls remain local to the execution daemon. Route a workspace's metered work to one owner. Execution recovery across hosts requires separate coordination. The database client uses `NoTls`, so the tested deployment uses a private Unix socket.

## Verification

Executed on the Linux build host under a 14 GiB memory cap, using PostgreSQL 19.0 and independent daemon data directories. The temporary cluster and build directory were removed after verification.

| Check | Result |
|---|---|
| `cargo test -p sig-store --locked` | 52 passed, including live relational DDL, SQLite migration, governance, and SQLite → PostgreSQL → SQLite archive replay. |
| `cargo test -p sig-pg --locked` | 9 passed. The differential suite exercised 200 command sequences, 24 dissent/publication races, row isolation, listener reconnection, and writes/replays across both public store APIs. |
| `cargo check -p sigd --tests --locked` | Passed. |
| `cargo test -p sigd --locked --test e2e_postgres -- --include-ignored` | Verified default SQLite startup and a two-process PostgreSQL deployment using the flag on one daemon and the environment variable on the other. Covered conflicting revisions, idempotent replay, cross-daemon search and WebSocket delivery, blob isolation, and live revocation. |
| Hosted MCP cursor regression | Passed against the live SQLite daemon and CLI. A peer's rejected steer acknowledgment leaves the producer's cursor intact. |
