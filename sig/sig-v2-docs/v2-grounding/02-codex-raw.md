# SIG v2 architecture review

**Build the Workspace directly into v2. Make the first demo a handoff between Ember and Alif.** Ember leaves a decision, a Git revision, and an unresolved question in a project thread from native Claude Code. Alif finds it the next morning from native Codex or `agy`, follows the evidence, and posts the result. Both can close their laptops between those actions. That demonstrates something a shared terminal, a Git remote, and a chat transcript each fail to provide alone.

The proposal’s deepest error is that **`sig join` grants Workspace membership, yet the document treats it as ownership of a process, a checkout, a credential, and a trusted observer.** Those are five independent authorities. A room token grants exactly the first. Every button, receipt, and sales claim should follow from the authorities SIG actually holds.

I reviewed the supplied proposal as the primary source. I also checked current harness, provider, Git, and OS documentation and ran the schema below against an in-memory SQLite database. The crate inventories, performance figures, and implementation status in the proposal remain unverified.

## 1. Four attachment modes, four different products at the process boundary

| Capability | Passive mirror · `sig watch` | Native hooks + `sig mcp` | Supervised local · `sig wrap` | Managed Linux/cloud · `sig-runnerd` |
|---|---|---|---|---|
| User action and friction | Select a repo/session and sharing scope. Existing session continues. | Install and trust a versioned adapter or register an MCP server. Continue using the native client. | Launch a new command through SIG. A fresh checkout can change paths, caches, editor state, and credentials. | Dispatch a job with declared inputs, image, resources, and identity. Native client can remain the front end. |
| Harnesses | Any **tested on-disk format**. A reader count establishes historical import coverage only. | Claude Code and Codex have event-specific hooks. AGY has MCP. Cursor has its own hooks. Zed can host external agents over ACP. Capabilities belong to a particular client, version, and session. | CLI/TUI or headless subprocess SIG starts. Launching a GUI executable may just signal an existing app instance. | Supported headless binaries, SDKs, or protocol servers in a pinned image. Desktop-only flows need a separate integration. |
| macOS / Linux / WSL2 | Where the writer’s files are accessible and the format is recognized. WSL and Windows may have different homes. | Where the native host can launch or reach the adapter. A Windows editor does not automatically share its WSL guest’s session. | Platform-specific PTY and lifecycle implementation. Linux sandbox guarantees depend on host configuration. | Linux host or supported Linux VM/provider. Mac and Windows clients can dispatch. |
| Live telemetry | Records the writer flushed, with gaps and delay. File changes may be visible at directory scope. | Tool event, arguments, result, prompt boundary, or explicit intent, exactly as exposed. MCP sees calls to SIG tools. | Child lifecycle, exit, captured output, and private working-tree changes. Structured events require a harness protocol. | Supervisor plus configured host-side sensors, gateway, and test collector. Every measurement has a scope and possible loss. |
| Steering | Durable inbox or copyable note. No input channel to the running process. | Agent calls `inbox_read`, or a supported hook adds context for a later model request. An owned protocol session can expose stronger controls. | Structured protocol if available. PTY input is keystrokes interpreted by the current foreground program. | Dispatch, cancellation, and a job-specific control protocol. An image running a batch command may accept no further input. |
| Reads, writes, symbols | Logged tool paths and unattributed directory changes. Shell reads frequently invisible. | Structured tool paths and reported intents. A shell command is opaque below the tool boundary. | Isolated tree gives a useful write diff. File reads require instrumentation beyond PTY ownership. | Enforced mounts and instrumented OS events can support bounded file claims. Opened file, bytes read, and symbol understood are distinct claims. |
| Git capture | Shared checkout observation only. No attributable per-run dirty tree. | Explicit checkpoints possible. Same shared-directory ambiguity. | Private writable tree plus quiescence or a filesystem snapshot gives a scoped checkpoint. | Supervisor controls writable volume, capture boundary, manifest, and artifact retention. |
| Credentials and spend | Owner’s native auth stays in place. No spend enforcement. | SIG tools have scoped Workspace access. Direct provider traffic remains outside SIG accounting. | Gateway can meter requests routed through it. On a normal laptop, direct credentials and alternate routes can remain available. | Gateway-only egress and no upstream secret in guest can enforce an admitted API budget within a bounded price model. |
| Sandbox | None supplied by SIG. | Native tool policy can block supported hook actions. No process-wide SIG boundary. | Optional OS policy. An ordinary same-user wrapper or linked worktree is unsuitable for hostile tenants. | Declared and tested isolation class, resource limits, network policy, and lifecycle control. |
| Facts admitted by hosted SIG | **Attested** by peer. Server can observe receipt of bytes. | **Attested** by peer, including hook output. | **Attested** by peer, even when the local measurement is excellent. | **Observed** only for facts measured within an enrolled trust boundary and verified for this job. **Decided** only by an authorized policy or human gate. |

### What the adapters can actually do

**Passive mirror.** A transcript file descriptor opened for reading gives SIG no handle to the writer’s stdin, controlling terminal, GUI event loop, or model session. Appending to a transcript may corrupt history. It does not deliver input. A watcher can report that a Bash tool received `rg pattern src`. It cannot enumerate which files the command opened, distinguish a cache hit from a disk read, or see an unrelated editor’s reads. A filesystem *change* notification is equally poor evidence of a read. Tree-sitter can map changed byte ranges at a specified revision to syntax nodes. A symbol cone derived from that mapping is an inference.

Treat `~/.claude`, `~/.codex`, and `~/.gemini` as discovery hints. Match the actual product, session ID, repo identity, worktree, and schema version. Gemini CLI and Antigravity having paths under `.gemini` does not give them a common log format. Handle partial last records, rename/rotation, truncation, forks, repeated history, and sessions spanning multiple repos. Record source offsets and gaps. If association is ambiguous, offer a session picker. Ship session metadata by default and let the user select content to publish. A correlated `tool_use_id` redactor can catch repeated known strings, but cannot certify arbitrary prose, encoded output, screenshots, or source files as secret-free. [Antigravity migration guide](https://antigravity.google/docs/cli/gcli-migration/)

**Native attachment.** On Claude Code, `UserPromptSubmit`, `PreToolUse`, and `PostToolUse` provide different boundaries. A matching hook can return `hookSpecificOutput.additionalContext`. Claude receives it on the next model request at the documented insertion point. A pre-tool hook can govern a supported tool invocation. A post-tool hook can describe a result after the action. Neither establishes what a subprocess did internally. Keep the hook on a short local timeout and read a local inbox so a SIG outage cannot stall the native harness. Codex also documents event-specific hook outputs. More importantly, a client controlling a Codex app-server session can call `turn/steer` with the thread and `expectedTurnId` and get acceptance or rejection. That is a real mid-turn feature worth integrating. It confers no control over an unrelated desktop session found on disk. [Claude Code hooks](https://code.claude.com/docs/en/hooks) · [Codex hooks](https://developers.openai.com/codex/hooks/) · [Codex app-server](https://developers.openai.com/codex/app-server/)

MCP gives all three founders’ target harnesses a much better common denominator. Expose Workspace search, document reads, thread replies, task updates, artifact references, voluntary claim intents, and an inbox. A human can explicitly ask the agent to use them. A registered tool does not guarantee the model will call it. Show a note as *queued*, *returned by hook/tool*, or *acknowledged by recipient*, using separate events. Keep the sender visible and scope delegated tools to the project. A teammate’s note should never acquire the authority of a system instruction or an approval. Cursor hooks, Zed ACP, and `agy acp` deserve native adapters where they improve the experience. None requires scraping an editor screen. [MCP tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) · [AGY MCP](https://antigravity.google/docs/mcp) · [AGY ACP](https://antigravity.google/docs/ide/extensions/acp/) · [Cursor hooks](https://cursor.com/docs/hooks) · [Zed external agents](https://zed.dev/docs/ai/external-agents)

**Supervised local execution.** The parent can allocate pipes or a controlling PTY, choose the child environment and cwd, register lifecycle supervision, and create a private writable tree before launch. Interactive TUIs need terminal size propagation, job control, signals, raw-mode restoration, alternate-screen handling, and correct foreground input ownership. A note injected while the foreground is a permission dialog or shell prompt can become an entirely different action. Preserve the TUI and deliver notes through a named harness capability. For batch execution prefer a parsed event stream such as `codex exec --json`, or Claude print mode with the supported structured input/output options. JSON **output** alone establishes no bidirectional input protocol. `ANTHROPIC_BASE_URL` selects a route only for clients and auth modes that honor it. Verify the actual request reached the gateway before displaying a meter. [Codex structured execution example](https://developers.openai.com/blog/eval-skills)

**Managed execution.** Put the supervisor, verifier, network policy, and receipt signer outside the writable guest. Give the job an immutable input manifest, independent writable volume, job ID and nonce, deadline, and a bounded egress identity. Collect exit status independently from the program’s own logs. A job can print “all tests passed” and exit unsuccessfully. A trusted runner can also faithfully execute a test suite the candidate weakened. Record the test definition’s digest and provenance. This distinction matters more to merge safety than the timeline renderer.

### The dirty-tree promise needs a precise replacement

Suppose Ember’s Claude session edits `a.rs` while Alif’s locally attached agent edits `b.rs` in the same checkout. Both sessions can have the same base commit. A scanner may see both files, either file, or different instants of each file. Assigning that scan to `refs/sig/runs/claude/dirty` manufactures authorship. A naive `git add -A` also competes with the developer for the real per-worktree `index.lock`, changes the staged set if it succeeds, and can stage unrelated private files. Deleting a lock to “recover” is unsafe.

Use two explicit capture contracts.

1. **Shared checkout.** On request, capture a *checkout checkpoint* with a scope manifest and consistency label. Leave the user’s index alone. Resolve a base OID, use a private temporary `GIT_INDEX_FILE` initialized from that tree, or build blobs and trees in a SIG-owned object database. Enumerate approved paths, handle deletions, executable bits, symlinks, and submodule gitlinks explicitly, and avoid following symlinks out of scope. Apply an explicit untracked-file policy. Record whether the captured representation includes raw bytes or Git clean-filter semantics. With an active writer, retry detected changes or label the capture best effort. An index isolated from Git locks provides no atomic snapshot of a live directory.
2. **Owned run.** Allocate one exclusive writable tree or overlay per run. A linked Git worktree isolates its index but still shares repo administration and objects. Use an independent clone or isolated object store for untrusted code. Quiesce all writers or take a genuine point-in-time storage snapshot. Build a commit from the captured tree, pin it in SIG’s private repo, and publish with `git update-ref <ref> <new> <expected-old>`. Object creation avoids the user’s index lock. Ref publication still uses Git’s locking. Persist checkpoints during the run. After host loss, advertise the last **durable** checkpoint and its age. “Exact tree at OOM” requires surviving storage and a supervisor that demonstrably captured it. [Git worktrees](https://git-scm.com/docs/git-worktree) · [Git ref transactions](https://git-scm.com/docs/git-update-ref)

## 2. Execution and money have nonportable boundaries

| Platform | Credible implementation and limit |
|---|---|
| Linux | Probe user and mount namespaces, `CLONE_NEWNET`, delegated cgroup v2 controllers, permitted mounts, and Landlock ABI. `bwrap` constructs the boundary specified by its arguments. Configure a read-only root, private writable mount, controlled descriptors, egress, and resource limits. Put descendants into a delegated cgroup before running user code and use `cgroup.kill` where supported. `PR_SET_PDEATHSIG` concerns the creating parent thread, has a setup race, and does not reap an entire tree. A same-kernel sandbox and a microVM are different isolation classes. [bubblewrap](https://github.com/containers/bubblewrap) · [cgroup v2](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Landlock](https://docs.kernel.org/userspace-api/landlock.html) · [parent-death signal](https://man7.org/linux/man-pages/man2/PR_SET_PDEATHSIG.2const.html) |
| macOS | Darwin has none of those four Linux mechanisms. Use process groups for cooperative descendant termination and `kqueue` `NOTE_EXIT` or an independently watched pipe-EOF lifeline for detection. Close unintended writer FDs. Detection alone kills nothing, and a detached descendant can leave a process group. APFS `clonefile` can cheaply copy eligible files on the same volume. Cloning a sequence of files does not freeze a live checkout or create Git worktree metadata. Treat deprecated `sandbox-exec` profiles as a version-specific local defense. Offer peer execution inside a Linux VM via Virtualization.framework with explicit mounts, quotas, and egress. An OCI image still needs that execution boundary. [Apple kqueue](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/kqueue.2.html) · [Apple Virtualization](https://developer.apple.com/documentation/virtualization) · [Apple sandbox discussion](https://developer.apple.com/forums/thread/661939) |
| Windows / WSL2 | Native Windows supervision uses facilities such as Job Objects and ConPTY. `bwrap`, Linux namespaces, `cgroup.kill`, and `prctl` are unavailable to a native Windows process. Inside WSL2, probe the actual Linux kernel and delegation. Require the distro’s Linux filesystem, ordinarily ext4, **for SIG’s supported worker profile**. `/mnt/c` can work for ordinary files but has different metadata, case, permissions, notification, and small-file performance characteristics. A read-only importer can have a broader support policy. WSL interop and host drive mounts also need explicit treatment before lending compute. [Microsoft WSL filesystems](https://learn.microsoft.com/en-us/windows/wsl/filesystems) |
| Hosted | Firecracker and Cloud Hypervisor are VMM choices. gVisor interposes a userspace application kernel with a different compatibility and security profile. Fly Machines, Modal Sandboxes, and Daytona are managed products with different control surfaces. Buy one backend first if it can demonstrate cancellation, egress restrictions, volume lifetime, cold start, region, cost, and evidence export. Owning a VMM is justified when these measurements or requirements demand it. A 4090, an ARM laptop, and a CPU microVM require different image, ISA, driver, memory, and data-locality scheduling. [Firecracker](https://firecracker-microvm.github.io/) · [Cloud Hypervisor](https://www.cloudhypervisor.org/) · [gVisor](https://gvisor.dev/docs/architecture_guide/intro/) · [Fly Machines](https://fly.io/docs/machines) · [Modal Sandboxes](https://modal.com/docs/guide/sandboxes) · [Daytona](https://www.daytona.io/docs/) |

**Peer compute has a second trust direction.** A VM can protect Ember’s laptop from a guest. Its ordinary host administrator can still inspect a teammate’s repo, job memory, and artifacts. Give each job an explicit list of eligible operators and data classifications. Start with owner-selected workers and outbound authenticated leases, so NAT does not require inbound SSH. Use lease expiry, heartbeats, cancellation, idempotent result admission, and fencing tokens for reassignment. Six slots describe concurrency, not six times the RAM, GPUs, or subscription quota. Show who will receive the source before dispatch.

**Replace `--share-keys 10.00` with a grant on an organization-funded gateway.** `keygate` is a credible candidate for that role. Store the actual provider key or cloud workload identity in a vault or isolated broker. Give workers attenuated grants constrained by workspace, job, model, provider, expiry, amount, and audience. Validate every caveat. A Macaroon can transport authority. It cannot maintain a globally decreasing balance across concurrent callers.

Before upstream dispatch, transactionally reserve the worst-case admitted cost, including bounded input, output, reasoning, cached-token categories, and billable tools where applicable. Pin the tariff and currency. Settle against provider-reported usage, release the remainder, and reconcile the invoice. Use fixed-point arithmetic with specified rounding and overflow bounds. `Pico(i128)` and `micro_usd` need an explicit conversion rule. A timeout after the upstream accepted a request is an *unknown liability*. Keep the reservation until reconciliation. If a particular endpoint has no enforceable upper bound, SIG cannot sell a hard dollar cap for it. Direct requests using credentials outside the broker are outside its ledger.

**Personal seats remain personal.** Consumer OAuth is a particularly bad funding rail. Refresh rotation can race across replicas. Clients, headers, TLS behavior, and prompt formats can change, and SIG has no contractual interface to undocumented compatibility or fingerprint checks. Five-hour and weekly usage windows are entitlement limits with provider-specific rules. They do not define a fungible `$10` balance. Both providers prohibit making an individual account available to others. Anthropic specifically restricts third-party routing of consumer-plan credentials. Running the native harness on an owner’s personal machine or personal runner for **that owner’s work**, then publishing the result, preserves the useful workflow. Letting other customers submit jobs through that seat can still make the account available to them even when no token leaves the machine. Use commercial API/BYOK, authorized organizational seats under their contract, or cloud-hosted models for SaaS. [Anthropic consumer terms](https://www.anthropic.com/legal/consumer-terms) · [Claude Code credential rules](https://code.claude.com/docs/en/legal-and-compliance) · [Anthropic usage windows](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) · [OpenAI terms](https://openai.com/policies/terms-of-use/)

## 3. Claims to strike or turn into measurements

| Proposal claim | What would make it true enough to publish |
|---|---|
| v1’s LOC, 224 triggers, 85 functions, or PostgREST explain `300–500ms` | Trace one real user action from input through render, network, authorization, SQL, fan-out, and invalidation. Counts identify where to look. They do not identify the critical path. Native-client economics also depend on the seat, provider, workload, and plan. |
| `~15 MB` static Rust binary, “any Mac or Linux/WSL,” or `npx` as zero setup | Publish signed artifacts and measured installed size per OS/ISA. Declare system Git, runtime, VM, and signing dependencies. macOS distribution has different linkage and signing constraints from static musl Linux. `npx` requires a working Node/npm path and downloads executable code. A browser-only viewer is the real zero-install entry. |
| 22 readers imply live mirroring; `21.5/24` establishes context fidelity | Publish a per-version matrix for historical import, live tail, typed events, and replay. Test handoffs on held-out work where the recipient must recover the correct base, decision, unresolved question, and evidence. Show the omissions and source links in every distilled pack. |
| Scrub 1 GiB in `<8ms`; 60 fps because Canvas + `Uint32Array` | Reading 1 GiB in 8 ms requires about **125 GiB/s** before decompression, parsing, transfer, or paint. A warm index can *locate* a viewport in 8 ms. Benchmark cold load, index build, warm seek, selected-frame decompression, and input-to-paint separately. Tile by time and lane, retain coarse summaries, fetch detail on demand. A 60 Hz display gives about 16.7 ms for the whole frame. Specify hardware, visible lanes, event density, and p95/p99. |
| `<1s` exact Git pull; `0%` prompt-cache bust | Report missing object bytes, RTT, throughput, checkout cost, LFS/submodule availability, and warm/cold state. A missing 100 MiB pack over 100 Mbit/s takes over eight seconds on the wire. A steer may preserve a cached prefix while adding charged input or changing future cache hits. Measure billed cached/uncached tokens per provider. |
| `merge-tree` composes K=4–8 in memory in `<15ms`; automatic culprit | `--write-tree` writes Git objects. Specify pairwise order and candidate parents, check conflicts and exit status, and test the **exact composed commit**. Disjoint paths can break the same API. Flaky tests and pairwise interactions may have no single culprit. Report “interaction” or “inconclusive” when appropriate. Gate `update-ref` on the expected base and recompute after a race. [Git merge-tree](https://git-scm.com/docs/git-merge-tree) |
| 2–5 ms `UNNEST` group commit; `<250 KB` Brotli; `~22k` fresh LOC | Measure durable acknowledgment with the stated fsync/replication policy, concurrent writers, cross-region RTT, and cold reconnect. Measure JS plus fonts, editor, decompressor, workers, parse time, and first actionable screen. Reuse estimates need an end-to-end fixture for each imported component. |
| Zero-OAuth `$5` public demo; “zero custody” private Git | No GitHub OAuth is achievable. A funded demo still needs a server-wide budget, restricted job template, short-lived grant, and admission limits across repeated joins. A service that receives a private pack, dirty tree, preview, transcript, or embedding has custody of those bytes. Offer **reference-only** mode and **hosted replica** mode with explicit retention. A PR integration needs its own scoped forge identity and branch policy. |

## 4. The product that merits a Workspace subscription

The home screen should answer three questions. **What needs my decision? What changed in my projects? Where can I pick up the work?** Start with a project/thread list, unread decisions and handoffs, active tasks, and linked diffs or previews. A thread opens directly at the cited message, document revision, run interval, or Git object. The timeline belongs one click inside a run or incident. For a founder returning after a week, a searchable decision with the diff it authorized is worth more than seven days of animated lanes.

The commercial store should own durable **identity, relationships, permissions, history, and retrieval**. Give projects, repos, channels, threads, posts, specs, tasks, runs, stream manifests, previews, artifacts, queue entries, and decisions stable addresses. Link `implements`, `discusses`, `produced`, `verified-by`, and `supersedes` across them. Keep credential *references*, limits, reservations, and settlements in the control plane. Give each cited Git object an algorithm-qualified OID, repo identity, and an availability state. A reference to a laptop-only commit should say where it can be fetched. Serve active previews from an isolated origin without Workspace cookies.

| Layer | What to keep, compare, and choose |
|---|---|
| Git/VCS | Keep `landd`’s useful scheduling logic if its gates survive adversarial fixtures. Use system Git as the compatibility reference for merge, pack transport, worktrees, and compare-and-swap refs. Benchmark `gix` for read-heavy history, diff, and indexing before taking on discrepancies in authoritative merges. Use forge-native required checks when the forge owns `main`. SIG cannot make a branch authoritative while another ungoverned writer can advance it. [Gitoxide](https://github.com/GitoxideLabs/gitoxide) · [Git ref updates](https://git-scm.com/docs/git-update-ref) |
| Sync | Keep `OrgRoomActor` only as an optional batching optimization. Use a database-serialized workspace cursor for correctness across processes. Compare Electric Shapes for selective Postgres replication when teams need large filtered projections. A custom, small **command** protocol still earns its keep for receipts, budget reservations, and portable local authority. Keep CRDT merging at the document boundary. [Electric Shapes](https://electric-sql.com/docs/guides/shapes) |
| Storage | Hosted Postgres 16/17 for transactions, SQLite WAL for a local authority/cache, immutable files or S3-compatible storage for content, and bare Git for versioned source. Keep `cv`’s seekable compression if range retrieval on actual traces wins. A storage engine per data access pattern is reasonable. A separate service per noun is expensive. [SQLite WAL](https://www.sqlite.org/wal.html) |
| Search | Begin with lexical search over messages, titles, decisions, and approved artifact extracts. SQLite FTS5 and Postgres `tsvector`/GIN are good deployment-specific accelerators. Evaluate Tantivy when the two backends need identical rankings or richer local search, and Zoekt for repo-scale substring/code search. Add embeddings only against a retrieval benchmark. Every hit should carry the source revision, match text, and authorized deep link. [FTS5](https://sqlite.org/fts5.html) · [Postgres text search](https://www.postgresql.org/docs/17/textsearch.html) · [Tantivy](https://github.com/quickwit-oss/tantivy) · [Zoekt](https://github.com/sourcegraph/zoekt) |
| Docs and threads | Start with Markdown bodies, immutable revisions, replies, mentions, stable anchors, and optimistic concurrency. For simultaneous rich editing compare ProseMirror/Tiptap + Yjs with Automerge under offline merge, Rust interop, schema evolution, export, and document-size tests. Ordinary posts and financial approvals need transaction semantics. Giving every entity a CRDT buys little. [Tiptap collaboration](https://tiptap.dev/docs/editor/extensions/functionality/collaboration) · [Yjs](https://docs.yjs.dev/) · [Automerge](https://automerge.org/docs/hello/) |
| Sandboxing and brokerage | Evaluate `keygate` as an API broker and `landd` as a verifier. Neither establishes isolation by being linked. Start with one hosted or dedicated Linux runner profile. Graduate to multiple providers after two implementations pass the same lifecycle, egress, budget, and receipt contract. |
| Front end | React is a reasonable choice. Use semantic DOM and virtualized lists for threads, tasks, and search, a real editor for docs, and Canvas for dense traces. Keyboard navigation, copyable text, selection, stable scroll anchors, deep links, and screen-reader access matter on the home screen. A worker can decode trace chunks off the UI thread. Benchmark those choices against ordinary founder workflows. [TanStack Virtual](https://tanstack.com/virtual/latest) |

Use the same `sigd` executable and protocol in solo, LAN, and hosted deployments. A user can create a thread or publish a handoff without first creating a task, mandate, or cloud account. CLI, MCP, REST, and the web client should call the same command handlers. Export ordinary Markdown, versioned JSONL with stable IDs and edges, verified blobs and manifests, and Git bundles for objects SIG actually holds. Include a restore test. An export with no working importer is a weak portability promise.

## 5. A concrete storage and sync design

**One workspace has one write authority at a time.** It can run on Ember’s machine, a LAN host, or SIG Cloud. A disconnected client keeps a local projection and an outbox of provisional commands. Reconnection submits those commands to the authority. It never manufactures canonical sequence numbers. Moving authority requires a fenced handoff or explicit import into a new workspace. “Local-first” need not imply solving arbitrary multi-primary consensus tonight.

### Thirteen trigger-free tables

The DDL below is the shared logical core. IDs are application-issued opaque text. `w` is the tenant boundary. `items` holds the addressable product nouns. A small versioned command schema constrains valid kinds, parents, edge types, state transitions, metadata size, and updates. `runs` is a typed extension. Search text is a bounded, rebuildable projection. Large content is represented by a digest.

```sql
CREATE TABLE workspaces (
  w TEXT PRIMARY KEY NOT NULL, name TEXT NOT NULL,
  head BIGINT NOT NULL DEFAULT 0 CHECK (head >= 0)
);
CREATE TABLE members (
  w TEXT NOT NULL REFERENCES workspaces, id TEXT NOT NULL, subject TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('owner','member','runner','gate','revoked')),
  PRIMARY KEY (w,id), UNIQUE (w,subject)
);
CREATE TABLE invites (
  w TEXT NOT NULL REFERENCES workspaces, digest TEXT NOT NULL, expires_ms BIGINT NOT NULL,
  uses_left INTEGER NOT NULL CHECK (uses_left >= 0), PRIMARY KEY (w,digest)
);
CREATE TABLE blobs (
  w TEXT NOT NULL REFERENCES workspaces, sha TEXT NOT NULL,
  bytes BIGINT NOT NULL CHECK (bytes >= 0), media TEXT NOT NULL,
  PRIMARY KEY (w,sha)
);
CREATE TABLE items (
  w TEXT NOT NULL REFERENCES workspaces, id TEXT NOT NULL, kind TEXT NOT NULL,
  parent TEXT, title TEXT NOT NULL, body_sha TEXT, meta TEXT NOT NULL DEFAULT '{}',
  rev BIGINT NOT NULL CHECK (rev > 0),
  deleted INTEGER NOT NULL DEFAULT 0 CHECK (deleted IN (0,1)),
  PRIMARY KEY (w,id), FOREIGN KEY (w,parent) REFERENCES items(w,id),
  FOREIGN KEY (w,body_sha) REFERENCES blobs(w,sha)
);
CREATE TABLE links (
  w TEXT NOT NULL, src TEXT NOT NULL, rel TEXT NOT NULL, dst TEXT NOT NULL,
  PRIMARY KEY (w,src,rel,dst), FOREIGN KEY (w,src) REFERENCES items(w,id),
  FOREIGN KEY (w,dst) REFERENCES items(w,id)
);
CREATE TABLE events (
  w TEXT NOT NULL, seq BIGINT NOT NULL CHECK (seq > 0), actor TEXT NOT NULL,
  op TEXT NOT NULL, request_hash TEXT NOT NULL, kind TEXT NOT NULL,
  data TEXT NOT NULL, at_ms BIGINT NOT NULL,
  PRIMARY KEY (w,seq), UNIQUE (w,actor,op),
  FOREIGN KEY (w,actor) REFERENCES members(w,id)
);
CREATE TABLE runs (
  w TEXT NOT NULL, id TEXT NOT NULL, mode TEXT NOT NULL, harness TEXT NOT NULL,
  producer TEXT NOT NULL, repo TEXT, base_oid TEXT, state TEXT NOT NULL,
  PRIMARY KEY (w,id), FOREIGN KEY (w,id) REFERENCES items(w,id),
  FOREIGN KEY (w,repo) REFERENCES items(w,id),
  FOREIGN KEY (w,producer) REFERENCES members(w,id)
);
CREATE TABLE receipts (
  w TEXT NOT NULL, id TEXT NOT NULL, target TEXT NOT NULL, issuer TEXT NOT NULL,
  class TEXT NOT NULL CHECK (class IN ('attested','observed','decided')),
  envelope_sha TEXT NOT NULL, seq BIGINT NOT NULL,
  PRIMARY KEY (w,id), FOREIGN KEY (w,target) REFERENCES items(w,id),
  FOREIGN KEY (w,issuer) REFERENCES members(w,id),
  FOREIGN KEY (w,envelope_sha) REFERENCES blobs(w,sha),
  FOREIGN KEY (w,seq) REFERENCES events(w,seq)
);
CREATE TABLE credentials (
  w TEXT NOT NULL REFERENCES workspaces, id TEXT NOT NULL,
  provider TEXT NOT NULL, vault_ref TEXT NOT NULL, PRIMARY KEY (w,id)
);
CREATE TABLE budgets (
  w TEXT NOT NULL, id TEXT NOT NULL, credential TEXT NOT NULL,
  limit_u BIGINT NOT NULL CHECK (limit_u >= 0), PRIMARY KEY (w,id),
  FOREIGN KEY (w,credential) REFERENCES credentials(w,id)
);
CREATE TABLE ledger (
  w TEXT NOT NULL, budget TEXT NOT NULL, request_id TEXT NOT NULL, leg TEXT NOT NULL,
  held_delta_u BIGINT NOT NULL, billed_delta_u BIGINT NOT NULL, seq BIGINT NOT NULL,
  PRIMARY KEY (w,budget,request_id,leg), FOREIGN KEY (w,budget) REFERENCES budgets(w,id),
  FOREIGN KEY (w,seq) REFERENCES events(w,seq)
);
CREATE TABLE search_docs (
  w TEXT NOT NULL, id TEXT NOT NULL, part INTEGER NOT NULL, plain TEXT NOT NULL,
  source_rev BIGINT NOT NULL, PRIMARY KEY (w,id,part),
  FOREIGN KEY (w,id) REFERENCES items(w,id)
);
CREATE INDEX items_parent ON items(w,parent,kind);
CREATE INDEX links_dst ON links(w,dst,rel);
CREATE INDEX events_actor ON events(w,actor,seq);
```

**What the DDL guarantees.** Tenant-qualified foreign keys prevent a thread in one workspace from linking to an item in another. The operation key prevents a retry from acquiring a second event. Neither a SQL `CHECK` nor a string named `observed` grants signing authority. Only `sigd` writes canonical state. It authenticates the principal, authorizes each command, and selects the admissible event or receipt class. Runner identities and gate identities have narrowly scoped operations. They cannot mint membership. Workspace-wide visibility is a deliberate initial product decision. Before selling private channels, implement authorization domains and filtered snapshots, cursors, search, blobs, and exports throughout. Hiding sidebar rows would leak the contents through sync.

**Dialect decision.** Keep two small repositories behind one command contract. Do not embed or supervise Postgres on every laptop. On Postgres use a transaction and workspace row lock, optionally batching writes with `VALUES`, `COPY`, or typed `UNNEST` where measured. SQLite uses `BEGIN IMMEDIATE`, one writer, bounded busy retries, `foreign_keys=ON` on **every connection**, WAL on local disk, and an explicit durability policy. `BIGINT` has integer affinity in ordinary SQLite and is not its `INTEGER PRIMARY KEY` rowid alias. Validate signed 64-bit bounds in both adapters. If adopting SQLite `STRICT`, translate `BIGINT` to `INTEGER`. Validate bounded JSON in the application. Postgres `JSONB`, SQLite JSON functions, and their binary representations are not a portable contract. Treat FTS DDL, binds, lock behavior, and query plans as backend-specific. Run the same command, replay, and conflict suite against both. [SQLite WAL](https://www.sqlite.org/wal.html) · [Postgres sequence semantics](https://www.postgresql.org/docs/17/functions-sequence.html)

### Wire contract and failure semantics

1. **Join.** A human-readable room name locates a workspace. A short-lived random invite grants redemption. Store its digest, atomically consume a use, issue a distinct revocable member/device credential, and keep it in the OS credential store. Loopback solo mode can bootstrap locally. Remote/LAN joins need an authenticated encrypted channel and a verified host identity. A leaked room name confers no access.
2. **Write.** `POST /v1/w/{w}/commands` takes `{v, op_id, verb, target, if_rev, args}`. Actor comes from authentication. Acquire the workspace write lock, check current membership, then compare `(actor,op_id)` and the canonical command hash. Identical retry returns its original result even if `if_rev` has since changed. Different payload under the same ID is a conflict. Validate preconditions, increment `head`, append **one canonical effect envelope** including result IDs, update projections, and commit together. Only then acknowledge `{seq,result}`. Conflicting doc edits return `409` with the current revision and preserve the local draft. Append-only replies commute. An independent SQL sequence can allocate in an order different from commit order and strand a delta client behind a gap. [Postgres sequences](https://www.postgresql.org/docs/17/functions-sequence.html)
3. **Read and subscribe.** `GET /events?after=S&limit=N` returns contiguous authorized events, next cursor, and high-water mark. `WS /live` sends coalescible head hints and ephemeral presence. A client can lose every WS message and still recover by polling. Subscribe and then catch up, or poll again after subscription. Apply each page and its cursor in one local transaction. Bound queues, page size, and retries. Evicted cursors get a snapshot of state and its cursor from the same database snapshot. Always reauthorize reconnect and blob reads. Local outbox entries are pending until canonical acknowledgment.
4. **Content and streams.** Upload bounded immutable chunks first. Verify length and digest, durably publish to a tenant-scoped path, then register and reference them. A crash before the SQL reference leaves a collectible orphan. Use a GC grace period covering in-flight writes and retained snapshots. Seal streams with a versioned manifest of chunk digests, offsets, lengths, time ranges, and codec. SIG can show transient deltas at low latency. Only sealed ranges earn a durable replay cursor. Store manifest references in events. Do not create an SQL row per generated token. SQL and object storage require a coordinated backup/restore watermark. A digest is an integrity check, never a download permission.
5. **Git and decisions.** Bare Git stores source and pins candidates. SQL records which repo, base, candidate, policy, evidence, and destination ref a queue item concerns. SQL commit and Git ref update cannot share an ACID transaction. Persist an authorization intent with an operation ID, perform expected-old ref update, then finalize the decision/result. Serialize gate writes per protected ref and retain an operation-specific Git marker in the ref transaction so recovery can distinguish “our update succeeded, then the branch advanced” from “another writer won.” For a forge-owned branch, use its check/merge API and reconcile its authoritative outcome. A queued intent must never render as a landed change. [Git ref transactions](https://git-scm.com/docs/git-update-ref)

The ordered log contains replayable **Workspace effects**. Secrets, invite material, and internal vault locators stay out of the member-readable stream. Security administration needs its own protected backup/audit treatment. Search joins against current visibility and deletion state before returning snippets. Deleting sensitive content requires index eviction, blob retention/GC rules, and a documented backup lifetime. An append-only log full of raw prompts would make that commitment considerably harder.

### What the three trust labels mean

| Label | Authority | Example displayed to a reviewer |
|---|---|---|
| **Attested** | Identified speaker or node made the statement. A signature can authenticate the speaker. | “Ember’s laptop reports `cargo test` passed on `abc`.” |
| **Observed** | A verifier accepts a measurement from a trusted collector for this job and scope, or makes the measurement itself. | “Runner R’s supervisor saw process exit 0 for test manifest T on candidate C under image I.” |
| **Decided** | Authorized human or policy applied a named rule to identified evidence and subject. | “Gate G accepted C onto `main` under policy P after approval A and receipt R.” |

Bind a signed receipt to workspace, job, attempt/nonce, subject digest, base/candidate, image and policy digests, collector identity/version, predicate and result, coverage or loss, and evidence digest. Verify issuer enrollment, key validity, signature, freshness/replay, and subject binding **server-side**. Keep the signing key outside the job. If hardware attestation is offered, verify the measured boot/runtime chain and bind the job key to it. Ordinary operator enrollment establishes trust in an operator, not hardware-backed attestation. A network deny policy can support “this egress path was disabled.” Silence from a lossy logger cannot establish “no egress occurred.”

`landd` can accept independently rerun results or perform authoritative verification itself. Approval binds to the effective human or delegated principal and the exact candidate. Two service keys controlled by the author do not satisfy `approver != author`. A newer candidate invalidates the earlier approval under a policy that requires review of exact content. Display the evidence and the gate outcome separately so a reviewer can see what the gate actually decided.

## 6. Tonight’s cut

**Ship one durable, searchable project thread that works from the web, CLI, and all three native harnesses through MCP.** The important product decision is to make the thread useful even if every passive reader breaks tomorrow. A founder can publish an explicit handoff with a repo, base OID, summary, and open question. A second founder can retrieve and answer it without a special chat client.

| Deliverable | Exact cut |
|---|---|
| Packages | `crates/sig-core` for versioned commands, validation, and effects. `crates/sigd` for Axum HTTP/WS, SQLite adapter, and local blob files. `crates/sig` for CLI and `sig mcp` stdio using the same HTTP client. `web/` for project/thread and search views. Reuse an existing package if it already passes the same contract. No requirement to link all of `cv` into the client. |
| Tables exercised | `workspaces`, `members`, `invites`, `blobs`, `items`, `links`, `events`, `runs`, `search_docs`. A run may be an explicitly self-reported native session. Use typed `repo`, `project`, `thread`, and `post` items. Remaining schema can enter with its first real use. Hosted Postgres support earns its compatibility claim when it passes the same suite. |
| HTTP | `POST /v1/join`, `POST /v1/w/{w}/commands`, `GET /v1/w/{w}/events`, `GET /v1/w/{w}/items/{id}`, `PUT`/`GET /v1/w/{w}/blobs/{sha}`, `GET /v1/w/{w}/search?q=…`, `WS /v1/w/{w}/live`. Bootstrap workspace and invite creation through the owner’s local control socket. Initial commands cover project/repo registration, thread creation, reply, and handoff publication. |
| CLI | `sigd serve --db … --blobs …`, `sig init`, `sig invite`, `sig join`, `sig thread new`, `sig reply`, `sig handoff --thread … --repo .`, `sig search`, `sig mcp`. `sig handoff` resolves the base with Git, previews the exact text and metadata to send, and records an explicit user assertion. No automatic upload of dirty files. |
| MCP | `workspace_search(query)`, `thread_read(id)`, `thread_reply(id,text,op_id)`, `handoff_publish(thread,repo_id,base_oid,summary,open_question,op_id)`. Register the stdio server in Claude Code, Codex, and AGY. Scope credentials per client. Return stable IDs, source revisions, and links. Prove a real tool call from each installed harness. |
| Web | `/w/{w}` shows projects, threads, latest reply, and handoffs. `/w/{w}/t/{id}` shows the conversation, base OID, author, and open question with reply input. Search returns a deep link to the matching post. Render optimistic pending state, durable acknowledgment, retry, and revocation explicitly. |
| Demo | Ember publishes from Claude Code. Alif opens the thread from a different machine, asks AGY to retrieve the open question, posts a Codex reply, restarts the server, and finds the complete exchange by search. Use an authenticated LAN connection or an existing TLS endpoint. A recording of this sequence is a credible investor demo. |

### `#tooth` acceptance tests

| Test | Deliberate failure and required result |
|---|---|
| Durable retry | Kill `sigd` after commit and before HTTP acknowledgment. Replay the same operation. Exactly one post, edge set, event, and search result survive. Reuse the ID with different content and require conflict. |
| Ordering and catch-up | Run two concurrent writers, drop WS, disconnect one client across several writes, then reconnect. Both projections converge to the same ordered contents. Interrupt page application and verify cursor and page roll back together. |
| Actual native use | Put a fresh random phrase in a private test thread. From each of Claude Code, Codex, and AGY, invoke search/read and post a distinct reply. Observe the server call under the correct principal and the durable visible reply. A direct JSON-RPC fixture covers protocol shape only. |
| Useful handoff | Give the second founder only the search phrase. They must recover the intended repo, base, question, and source post after the originating session exits. A same-title thread on another project must remain distinguishable. |
| Tenant and credential boundaries | Reuse an expired or spent invite, guess a second workspace’s post/blob ID, and try search and WS after revocation. Require denial without leaked titles, snippets, bytes, or subsequent hints. Put a canary in an unrelated local transcript and untracked file. Explicit handoff must transmit neither. |
| Blob integrity | Interrupt upload, submit a mismatched digest, and restart after file publication but before reference creation. No successful handoff may reference missing bytes. An orphan must be recoverable or collectible. |
| Native independence and latency | Stop `sigd` while each harness is doing ordinary work. Native editing and provider access continue. Measure thread open, local search, reply acknowledgment, and remote visibility separately on the founders’ machines. Publish p50/p95 and dataset size before using a speed claim. |

Three further tests determine when the ambitious features can appear in the UI. **For capture**, race two sessions in one checkout while a user has staged changes. Require unchanged user index and zero per-run attribution; then repeat with isolated trees and verify the restored manifests. **For verification**, submit a peer-signed “Observed” result, replay a valid receipt against a different candidate, and advance the base during verification. All three must fail the gate. **For money**, race two $7 reservations against one $10 grant and interrupt the admitted request after upstream acceptance. At most one dispatch succeeds and its liability survives the timeout.

The only implementation check I performed here was the in-memory SQLite DDL smoke test. All 13 tables were created with foreign keys enabled. SQLite rejected a duplicate actor operation and a cross-workspace parent reference. Postgres execution, harness integration, runner isolation, and latency are acceptance work. **The first milestone worth calling shipped is Alif successfully resuming Ember’s real work from his own tool after the originating session is gone.**