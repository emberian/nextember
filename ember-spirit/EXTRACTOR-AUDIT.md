# Extractor audit

## Revision, 2026-11-25: one corpus, nothing held out

The first draft of this skill held out one session in ten for a blind prediction test. Ember reviewed that and reversed it: the held-out sessions were 3,623 of their real steers, and a seven-way classifier table was not worth losing them. This edition therefore differs from everything below in four ways.

1. **The split is gone.** All 3,623 held-out turns (432 sessions) were merged into corpus.jsonl, which now holds 42,182 turns from 4,352 sessions across 25 source strata, sorted by timestamp, with zero duplicate turn IDs. Where the sections below say "training" or "held-out", read them as a description of how the first draft was made.
2. **The evaluation is withdrawn.** Its report, script and summary block were deleted, and its working files were archived out of the skill. No accuracy claim is made for this skill.
3. **The guide was rewritten** by a different model family over the full corpus, with a second mining pass aimed at the reclaimed sessions and at October to November 2026, which the first draft's live reader had seen only 139 records of. VERIFY-REPORT.json records how many distinct turns the rewrite cites, and how many of those come from the reclaimed sessions and from October 2026 onward.
4. **Quote verification now covers every blockquote** in the master file and every slice against the unified corpus: exact substring, matching month, no redaction marker.

What did not change: the extraction adapters, the speaker-attribution rules, the secret masking, and their limits as described below. Speaker attribution still depends on upstream sender fields; a small number of retained turns are Ember relaying or pasting another party's words, and the rewrite avoided quoting those.

The remainder of this file is the first draft's audit, kept as written apart from the two sentences that described the split in the present tense.

This private corpus represents recoverable, attributable turns on this machine through 2026-11-25. A catalog entry can be an empty file, a fork, an autonomous worker, an unsent draft or metadata about a lost conversation. Those entries do not establish a human exchange.

## Corpus and routing

The first draft split the corpus into 3,920 training sessions (38,559 turns) and 432 held-out sessions (3,623 turns). That split no longer exists: see the revision note above. The assignment is the unsigned big-endian BLAKE2b digest of the UTF-8 session ID, using an eight-byte digest, modulo ten. A zero selects the holdout. Counts refer to sessions surviving filtering and deduplication. Whole sessions are assigned before reader sampling. Forked web conversations use native conversation IDs. Bridge windows share the channel ID.

At the time of the first draft the root corpus.jsonl contained training records only. It now contains every record. The session index lists counts by source. The turn index supplies byte offsets and record lengths within each split. Corpus neighbors carry at most 500 preceding and 400 following characters of available visible agent speech. The mid-task flag means there was preceding agent speech. It does not decide whether the user made a correction. Prompt-only histories have empty neighbors.

Each reader shard keeps complete retained human passages and short adjacent excerpts. The full training record can be recovered by turn ID. Sessions are routed to their predominant decision era or project family. The sampler interleaves months, sources and decision cues with caps on repetitive long sessions. It spends a fixed byte budget on both short and longer passages. This is an evidence-discovery sample. Its proportions do not estimate how often Ember gives a particular steer.

| Training shard | Turns | Sessions | Bytes |
|---|---:|---:|---:|
| shard_1_nov2026_and_live_cv.jsonl | 1,348 | 140 | 699,957 |
| shard_2_summer_fall_systems.jsonl | 1,268 | 361 | 699,870 |
| shard_3_foundations_bridge_interiority.jsonl | 1,241 | 706 | 700,000 |

## Evidence boundaries

Native sender fields, session provenance and speaker delimiters determine eligibility before content matching. The text field stores a contiguous surviving human-authored span after whitespace trimming, conservative paste cuts and secret masking. Some sources supply only a day or month and some have no trustworthy date. Only primary training turns can supply a guide quotation. An archive rewrite, copied history, human turn containing an unattributed quotation or role label alone cannot establish authorship. Short acknowledgments can occur independently. Long turns with identical whitespace-normalized text compete for a single record across all sources, including forks. Short duplicates use timestamp or context as an additional key. The version with better context usually survives. An exact turn ID proves the span is in the retained text. Speaker attribution also depends on the upstream format and the filters.

The source registry, redaction notes, CLAUDE.md stratigraphy, nine synthesis files, enrichment inventory, instruction-file tree and memory tree inform terminology and suggest places to check. They include model-written text and older summaries. They never supply speakers, quote rows or test labels. Old secondary summaries can describe historical sessions in either split. The blinded model never sees the raw answers, while estimated generalization to previously undocumented history remains uncertain.

## Privacy and integrity revision

All project artifacts are written under the private, non-repository root with a 077 umask. Local source paths are read-only. No corpus publication, repository write, SSH or transfer to a build host is part of this pipeline. Bulk cv reads use frozen mode and a workspace-local temporary directory. Some initial frozen catalog and format inspections preceded that temporary-directory override. Transient SQLite scratch outside the workspace during those inspections cannot be independently ruled out. A launcher created empty status files with mode 0644 inside the 0700 root. They were tightened to 0600.

The extractor first masks credential forms, then checks encoded representations and scrubs again. It handles service prefixes, bearer/basic auth, JWT, cookies, connection strings, environment assignments, private keys, long hex, OAuth and common prose disclosures. The two additional values identified by audit are tracked only by digest. Final excerpt boundaries are scanned. Numerical checksums and non-secret high-entropy strings can be over-redacted. Unknown credentials without a recognizable shape or context can still evade detection.

A training-side spot check after the first READY found chat timestamps, replay suffixes and ordinary-language credential disclosures. The final build reapplied those filters, included additional authenticated source rows, and preserved eligible reader assignments. Reader quotes are rechecked against the final shard and training corpus. Invalid evidence is withdrawn. The retained reader views, launcher logs, directory modes and final corpus receive a separate pass.

## Reader coverage

One original live reader stopped on a cybersecurity flag before producing any findings. Its replacement received a constrained view of 139 collaboration and design turns without agent outputs. It did not examine the full live shard. The summer/fall and foundation readers received their own full shards. The lead also searched the full training partition for cross-checks and rare decision contexts, including the founder collision, proof ownership and frame budget. Independent reader agreement is recorded by specific decision, with single-reader or lead-only detail identified as such.

## Claude Code source audit

Before extracting training or evaluation records, I compared three training-side primary files from the private release. Session IDs below use the same BLAKE2b-64, big-endian split as the extractor.

| Primary session | What a record inspection established |
|---|---|
| 058957a5-7946-4f41-8a82-a36effb30331 | A genuine user string alternated with assistant thinking, tool use and visible text. A later user-role array was a tool result, including tool provenance on its envelope. |
| 0a70c8e5-bd92-4bae-af44-d1f94b35b40c | The first user-role string was a meta local-command caveat. A second user-role string contained the command-name and rendered command output. Both are ineligible. |
| 172d4cbb-60d8-41a9-b164-a14c8d5b92d1 | Assistant speech, hidden thought, tool calls and a failed computer tool were separate events. Only visible speech supplies adjacent context. |

Three older flat agent files (ad1db58, a35fac5, aaa39bf) all carried agentId and a true sidechain flag, including on their user-role prompts. The adapter selects only primary UUID filenames directly under project directories. Agent files, workflow journals, nested lanes and flat compaction derivatives never enter the adapter. Parent session IDs on copied turns must match the selected primary file. Release copies win per stable message UUID. Supplemental live events merge in timestamp order.

An additional training-only scan of recent envelopes distinguished typed/queued CLI human origins, system task notifications and SDK-originated work. Many SDK prompts assign synthetic roles or repeated scout briefs. The adapter conservatively excludes SDK-launched sessions, recognized synthetic first-turn lane assignments, compaction summaries, local-command frames, plan replays, tool-use results, thinking, images and skill instructions. Old formats without affirmative origin metadata use the available envelope, path and content tests. These tests reduce attribution risk without authenticating the operator of an old terminal.

Public and private archives had 2,388 and 2,306 primary UUID files respectively. Ninety-five public primary IDs supplement the private archive. All eight historical Claude roots registered in aidev and the persvati project mirror were also searched. All 3,446 v2-extracts names were checked against primary filenames. The 1,058 unmatched names belong to agent traces or parent IDs with surviving subagent traces only. The rendered text loses original boundaries and can place an agent assignment under a USER label. It supplies no additional verified primary transcript. No memory file or synthesis author is treated as an Ember speaker.


## Interactive Codex and Antigravity audit

Before extraction I inspected three train-side Codex formats. The January CLI rollout beginning 019bd1a7 contains environment context in a user-shaped message. The February command-mode example 019c86e6 carries repository scaffolding and an automated review request. A November interactive rollout beginning 01a1e3e0 separates typed text and AGENTS.md using content item kinds, and serializes inter-agent delivery as another response type. Other November command-mode sessions called themselves user threads. The adapter therefore requires an interactive source and originator, excludes parent/worker metadata, removes harness context, and admits typed user blocks when block provenance exists. It opens plain and Zstandard rollouts. It uses visible message blocks for assistant context. Frozen cv listed 6,898 Codex rows at audit time.

Antigravity top-level train examples b2b581fc, 7bc0387b and 6fb3362f contain USER_EXPLICIT USER_INPUT records wrapping user requests, PLANNER_RESPONSE records with model prose, and tool/system records. Child conversations also have their own brain directory. An independently launched worker can present a genuine-looking request envelope. The adapter checks the read-only conversation summary database for depth zero and an empty parent, then requires agreement between the request and terminal input history. It takes just the text inside the envelope, preserving the original bytes after boundary whitespace trimming. Extractor-wide paste handling removes embedded logs. The full transcript takes precedence over its truncated companion. The indexed database snapshot and terminal input history can lag active chats or omit imported chats. Those omissions protect authorship at a cost to recall. Frozen cv discovery and a training-side cv show confirmed the separate prompt, model and tool roles. Counts of rejected, unknown and accepted sources are recorded in stage-live.stats.json.

The full staging pass recovered 3,528 Codex turns and 933 Antigravity turns before cross-stratum deduplication. The three unreadable Codex rollouts are zero-byte files. A real training-only post-pass caught goal-mode continuations inside user-role messages, paste/attachment headers, ambient browser state, and a named founder inside Discord markup. The adapter now drops these wrappers or keeps the text after the desktop request boundary, and the regenerated staging file has no training messages starting with these known contaminant markers. Terminal history was used for Antigravity certification. The Codex terminal history also contains 36 inputs from six sessions unrepresented in the initial stage, without independently certified neighbors in that stage.

The final pass also inventoried the 55 Codex rollouts under archived_sessions. Five were interactive desktop sessions, 47 were child workers and three had an unrecognized launcher. The archived files contributed 35 eligible records from 5 sessions before deduplication. Across both live harnesses the final stage then contained 4515 turns. The counts above describe earlier diagnostic snapshots.


## Foundational transcript audit

The adapter reads two local Claude.ai accounts, fourteen ChatGPT export shards, Bridge raw windows, the original Claude store, raw transcript mirrors and Claude prompt histories. Source files are opened read-only. Account conversation UUIDs, channel snowflakes and original session UUIDs determine the split. The central stage filters harness scaffolding and scrubs secrets twice before writing. The counts below precede deduplication across sources.

| Source | Candidate user events | Retained stage rows | Distinct retained sessions |
| --- | ---: | ---: | ---: |
| Claude.ai, both accounts | 2,371 | 2,223 | 369 |
| ChatGPT | 3,901 | 3,616 | 1,301 |
| Bridge windows | 1,508 | 1,156 | 10 |
| Original Claude store | 23 | 6 | 3 |
| Raw Cursor/Claude and persvati transcript mirrors | 272 | 249 | 112 |
| Mac snapshots, live history and persvati history | 33,219 | 29,003 | 1,871 |
| Grok browser recovery | 1 | 1 | 1 |

**Web accounts.** Three account conversations (d744fb50, 4c7b6187, 33c3894e) and three from the second account (31dea73b, dd0f9994, c1c373fb) expose sender, message UUID, parent message UUID, created-at timestamp, authored text blocks and separate attachments. The adapter keeps human and assistant body fields. It excludes attachments, files and thinking blocks. ChatGPT checks spanned three shards, including conversations 0038d588, 42d6596a and 6740000d. The mapping distinguishes message-author role, payload type, recipient and channel. The adapter excludes tool calls, configuration, hidden messages, multimodal attachments and non-final reasoning. For both tree formats the adapter walks parent pointers and breaks linear streams at forks. A sibling can inherit only its own parent’s preceding assistant text. An ambiguous next reply at a fork is left blank. Some exported conversations are empty or contain no admissible human turn.

**Bridge.** Channel headers precede delimiter-bounded messages with author handles. The dregg-q, emerg-grammar and K3 exports each had an independently inspected channel and a block from 3221229683. The archive synthesis identifies this handle as Ember. Third-party humans and unknown senders break adjacency. Known models can supply context. All windows for a channel reuse its ID. A labeled human block in the emergent-grammar room includes a six-figure pasted transcript. The adapter excludes a block exceeding 1,800 characters or containing quoted lines, a speaker prefix, fence, XML tag or timestamped paste. The source has no per-message wall clock. Only the documented room month is recorded, June 2026 or July for the constitution room. Room IDs and global deduplication matter because exports share material, including forks of the basin.

**Prompt histories and surviving transcripts.** The persvati and Mac histories expose session ID, millisecond timestamp, project, display text and a separate paste map. Samples include fafa0c52, f85377eb, 662eccde in persvati and 57e2a46e, b703adfa, db854a95 in the oldest Mac root. The adapter normalizes epoch timestamps to UTC and leaves both agent excerpts empty for history-only material. It drops populated paste maps, paste placeholders, malformed rows and entries with no original session ID. For example, 298 unpasted records in the oldest Mac history lack that ID. The derived dregg, elide and rest prompt banks omit session ID and conversation context. The richer original histories supply attributable records. Old-store rows expose role, UUID, parent, sidechain and ISO time (2f653f1c, 4aa1cb97, 8bbec48f checked). Raw Cursor mirror samples f1018dbc, 56f72015, 7f9506ff use Claude-shaped messages. Sidechains, SDK workers, summaries, meta prompts and tool blocks are filtered.

**Embedded attributions.** A training-only audit found named chat participants, IRC, copied code, document headings and quotations inside user-role messages. The adapter retains a contiguous prefix up to the first recognized paste, or excludes the whole turn when the paste starts at the beginning. The filter can lose authentic wording that resembles source code or a quoted passage. Unmarked third-party paraphrases cannot be authenticated from the original role label alone.

**Other archaeological strata.** Seven recovered ChatGPT search-preview conversations carry message IDs and text without speaker roles. Unsent drafts, raw gists, shell and VCS records, synthesized notes, memory files, browser history, IDE summaries and browser account indices do not identify complete authored turns. They contribute no quote rows here. The recovered Grok web cache contains one attributed human/model exchange in fbd21900. It is included from the original browser cache with native message-parent links and both original timestamps. An exact-text check found no matching row in the other three stages. OpenClaw session 3f28190c-96fa-4d73-b37c-251dcccb3f9b is the sole JSONL in the local agent sessions directory and is a permanently excluded synthetic secret-canary fixture containing tool results. Its source-format inspection exposed synthetic contents. Its UUID hashes to the held-out partition and the excluded fixture contributes neither training examples nor evaluation candidates. OpenClaw has fewer than three files and the two Claude.ai exports contain many conversations per file.

**Bridge identity and temporal resolution.** In the original gamer window (channel 1516900366149484614), a short block under 3221229683 identifies the speaker using the cmr/ember account distinction. Nearby, the same account replies to an address from GeminiPro. The text is present in the wow and blackbirdpencil2 overlapping windows, representing a single exchange. The separate cmr handle is never mapped to Ember. The native headers specify channel, model and export settings without message timestamps. The June 19 and June 22 archive copies and both July 4 constitution originals have local download modification times matching the cited archaeology, which establishes when these windows were captured. The grouped room copies have later timestamps from redistribution. Channel snowflakes date room creation only. Of the 54 distinct numeric-handle blocks in the July windows, 31 occur verbatim in the June windows. The Bridge timestamp is the **window month**, an upper bound for inherited context. An apparent June-to-July change requires additional evidence that a July utterance originated in that month.


## Frozen local cv inventory

The catalog listed 11,564 entries at extraction. The supplemental adapter selected all 1,580 entries in the ten harnesses assigned to it. Claude Code, Codex, Antigravity and OpenClaw use separate native adapters. Browser account exports and Bridge rooms use their archived conversation and speaker records.

## Ground truth checks

Two training-side examples per harness were inspected where available. Cursor's parent conversation exhibited ordinary prompt/reply traffic. A second Cursor entry had the same human origin marker on its first message, but the lineage recorded an explore agent, its parent ID and the spawning tool call. The latter is a whole-session exclusion. Devin showed the same distinction between the top-level session and a named child. OpenCode carried separate user prompts, assistant replies and tool results. Kimi Code carried both real prompts and injected-context user messages, as well as an explicitly assigned engineer brief that appeared under the human role. Grok wrapped both legitimate requests and machine-authored audit briefs in user_query. Two Hermes samples were identical scripted tool-invocation fixtures. Some sampled Gemini and LM Studio sessions had no discernible human prompt.

The adapter reads cv's structured IR. It admits only single text blocks with prompt kind and human origin. It rejects tool results, injected context, system prompts, reasoning blocks, reply attachments and linked child sessions. It unwraps a complete Grok user_query before testing its text. A worker-style opener excludes the whole session; subsequent detected automation cuts the local turn sequence. Each surviving prompt passes through the shared paste filter and two credential-scrubbing passes. Origin metadata and a filter cannot establish authorship of an unmarked pasted instruction. Dates remain empty where native messages lack a timestamp. An absent working directory falls back to the harness name and is not evidence of a project.

Ten local workers read frozen IR in bounded batches. Bulk reads route SQLite scratch into the private batches directory. Neither the intermediate corpus nor this inventory records entire tool outputs.

## Counts before cross-source deduplication

| Harness | Catalog entries | Child | Automation | Empty | Read errors | Sessions with retained turns | Retained turns | Dated turn range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| cursor | 186 | 1 | 0 | 3 | 0 | 166 | 336 | 2025-10-02 – 2026-05-29 |
| devin | 8 | 6 | 0 | 1 | 0 | 1 | 3 | 2026-10-04 – 2026-10-04 |
| gemini | 722 | 0 | 657 | 27 | 0 | 34 | 179 | 2026-02-07 – 2026-02-11 |
| grok | 30 | 0 | 8 | 4 | 0 | 11 | 12 | unknown |
| hermes | 14 | 0 | 7 | 4 | 0 | 3 | 3 | 2026-06-23 – 2026-06-23 |
| kimi | 174 | 0 | 4 | 15 | 0 | 150 | 389 | 2026-01-27 – 2026-05-27 |
| kimi-code | 55 | 0 | 14 | 0 | 0 | 28 | 150 | 2026-06-12 – 2026-11-15 |
| lmstudio | 54 | 0 | 0 | 4 | 0 | 46 | 107 | unknown |
| opencode | 328 | 172 | 0 | 43 | 0 | 111 | 671 | 2025-12-22 – 2026-01-05 |
| zed | 9 | 0 | 0 | 0 | 0 | 9 | 30 | unknown |


The final Claude replay used the tightened origin checks, including explicitly human-origin turns in supported mixed sessions. It staged 37,875 turns in 1,821 input streams. The per-adapter files in batches/stage-*.stats.json report the final extraction counts. Earlier figures in the format notes document the initial inspections.

## Corpus closeout

After sealing the guide, the lead reconciled Codex terminal history against the retained native-session index. The scan found 36 submitted entries in otherwise unrepresented IDs. The full corpus now includes 26 additional training turns after filtering and duplicate removal. Those entries carry no invented neighbors and played no part in synthesis or scoring. The frozen guide used 38,533 training turns from 3,917 sessions. The held-out file, all three sealed reader shards, the guide used for prediction, and the scored cases retained their pre-closeout contents.
