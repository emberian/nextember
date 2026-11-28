# 08 — GPT-6.2 Astra Write-Enabled Kernel Contraction & Cross-Family Shingle Ledger

**The Wave 2 checkpoint passed the all-target Rust check with zero compiler warnings.** The SDK regenerated and built, and the SDK, web, and site typechecks passed. I verified the final Wave 2 edits against a snapshot based on `e29a1568` because the next wave was already changing the shared checkout. That checkout still has two build blockers, detailed below. I posted `done` to `xbus` and made no commit.

## Kernel changes

| Area | Result |
|---|---|
| Git custody and merge | The push jail checks normalized, case-insensitive collisions across file and directory names. Bare patches preserve executable modes and reject file/directory overlap. The keyed merger shrank from **1,649 to 1,599 lines**. It preserves attached docs and attributes, and surfaces an explicit conflict when concurrent edits to repeated `impl` blocks, conditional declarations, or TypeScript overloads cannot be composed safely. [Keyed merge tests](/tmp/sig-shared-swarm/w2-final-boundaries-3760.log) |
| Streaming and money | SSE framing handles split CRLF and multiline events. Dropping a downstream body cancels an idle provider stream. A socket-level test measured **7 nanodollars settled** for the completed request and the full outstanding hold transferred to unknown liability on cancellation. Secret scrubbing also covers a registered secret that prefixes a longer credential. [Settlement test](/tmp/sig-shared-swarm/w2-cancel-verified-3760.log) |
| Storage and PostgreSQL | Revision 16 expunges earlier message revisions within the owning workspace. A live PostgreSQL 19 upgrade test used identical message IDs in two workspaces and confirmed the other workspace’s body survived. SQLite, rebuilt search, bundle export, TLS channel binding, and clamped settlement passed their targeted checks. [Storage and transport tests](/tmp/sig-shared-swarm/w2-boundaries-3760.log) |
| Verification and authority | Probe reuse now accounts for workspace, source, and runtime identity. A real Lean worker rechecked a changed document and was reaped when idle under macOS Seatbelt. Capability attenuation preserves repository intersections and rejects ambiguous nonce inputs. Transcript divergence now requires an identifiable producer before attributing a diff. [Lean and Seatbelt](/tmp/sig-shared-swarm/w2-lean-and-kernel-final-3760.log) · [Attribution and command routing](/tmp/sig-shared-swarm/w2-wire-3760.log) |

## Web and SDK changes

Oracle critiques stay attached to the originating document. Compare and receipt previews use tickets bound to the selected run and artifact. Inspector steering retains the correct editor focus, and split-diff copy preserves the selected column in either drag direction. Deleted-line comments now use coordinates verified against the displayed base revision. A browser regression switches historical patchsets and confirms an orphaned comment cannot appear on an unrelated new line. [Preview iframe](/tmp/sig-shared-swarm/w2-receipt-3760.log) · [Split copy](/tmp/sig-shared-swarm/w2-dom-copy-3760.log) · [Historical anchors](/tmp/sig-shared-swarm/w2-anchor-history-3760.log)

Promote Steer’s SDK type, launcher, and workflow now agree on the required input: policy text or a source thread/message pair. The repair and calibration CLI inputs and hosted MCP dispatch passed targeted checks. [Workflow contracts](/tmp/sig-shared-swarm/w2-workflow-contract-3760.log) · [CLI and MCP](/tmp/sig-shared-swarm/w2-wire-3760.log)

## Verification and remaining blockers

**48 distinct targeted Rust tests, 78 web and SDK unit tests, 10 Playwright scenarios, and 8 Python SDK tests passed.** The browser checks included both themes with zero axe violations on the tested surfaces. Strict code policy reported **0 errors and 418 warnings**. [TypeScript and unit tests](/tmp/sig-shared-swarm/w2-snapshot-packages-3760.log) · [Accessibility](/tmp/sig-shared-swarm/w2-browser-expanded-3760.log) · [Python](/tmp/sig-shared-swarm/w2-pytest-3760.log) · [Strict policy report](/tmp/sig-shared-swarm/w2-final-policy-3760.log)

The final shared-checkout Rust build reached `biscuit-auth 6.0.0` and failed on five imports gated by its disabled `datalog-macro` feature. The live SDK generator also found stale wire output, and its regeneration run encountered workflows importing removed TypeSwarm exports. I sent the diagnostics to the owners of both migrations. **A clean build of the combined shared checkout remains outstanding.** [Live Rust build](/tmp/sig-shared-swarm/w2-current-check-last-3760.log) · [Live generator check](/tmp/sig-shared-swarm/w2-live-program-last-3760.log) · [Regeneration errors](/tmp/sig-shared-swarm/w2-current-ts-refresh-3760.log)
