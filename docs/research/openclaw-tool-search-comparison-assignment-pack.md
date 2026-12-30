# OpenClaw Tool Search comparison and assignment pack

**Status:** Condition A approved 2026-12-27 America/New_York, with the pre-start controls in `docs/research/openclaw-condition-a-prestart-controls.md`. A-chat turn 1 is recorded in `docs/research/openclaw-condition-a-chat-turn-1.md`. A-chat turn 2 is recorded in `docs/research/openclaw-condition-a-chat-turn-2.md`. A-chat turn 3 is recorded in `docs/research/openclaw-condition-a-chat-turn-3.md`. A-chat turn 4 is recorded in `docs/research/openclaw-condition-a-chat-turn-4.md`. The completed six-turn A-chat script is recorded in `docs/research/openclaw-condition-a-chat-six-turn-report.md`. Broader software-operator architecture is recorded in `docs/research/openclaw-general-software-operator-architecture.md`. Capability composition is recorded in `docs/research/openclaw-capability-composition-investigation.md`. Executable procedures and demonstration-based learning are recorded in `docs/research/openclaw-executable-procedures-and-demonstration-learning.md`. CUA perception and screen-to-action integration are recorded in `docs/research/openclaw-cua-perception-and-screen-to-action.md`. The empirical integration test plan is recorded in `docs/research/openclaw-empirical-integration-test-plan.md`. A-chat is complete. A-files failed and is recorded in `docs/research/openclaw-condition-a-files.md`. A-teach was inspected and recorded in `docs/research/openclaw-condition-a-teach.md`. A-teach isolation failed: the teaching message was appended to the A-files session. A-recall failed and is recorded in `docs/research/openclaw-condition-a-recall.md`. Condition A findings are consolidated in `docs/research/openclaw-condition-a-consolidated-report.md`. Condition A is accepted as recorded. Condition B baseline investigation is in `docs/research/openclaw-condition-b-baseline-investigation.md`. Phase 1 evidence archival is accepted as complete and is in `docs/research/openclaw-condition-a-evidence-archive.md`. Phase 3 session-memory exclusion is in `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`. Snapshot hashes still match. The original A-chat and A-files scripts stay unchanged. Condition B configuration and controlled B-chat and B-files are approved. The pre-start record is in `docs/research/openclaw-condition-b-prestart.md`. B-chat turn 1 is recorded in `docs/research/openclaw-condition-b-chat-turn-1.md`. B-chat turn 2 is recorded in `docs/research/openclaw-condition-b-chat-turn-2.md`. B-chat turn 3 is recorded in `docs/research/openclaw-condition-b-chat-turn-3.md`. B-chat turn 4 is recorded in `docs/research/openclaw-condition-b-chat-turn-4.md`. B-chat turn 5 is recorded in `docs/research/openclaw-condition-b-chat-turn-5.md`. B-chat turn 6 is recorded in `docs/research/openclaw-condition-b-chat-turn-6.md`. The six-turn A/B conversational comparison is recorded in `docs/research/openclaw-condition-ab-chat-consolidated-report.md`. B-files is approved. Preflight is recorded in `docs/research/openclaw-condition-b-files-preflight.md`. B-files failed and is recorded in `docs/research/openclaw-condition-b-files.md`. The A/B files comparison is recorded in `docs/research/openclaw-condition-ab-files-comparison.md`. The completed A/B conversational and filesystem comparison is accepted. Tool Search rollback was executed. The final report is `docs/research/openclaw-tool-search-final-report.md`. The A/B Tool Search experiment is closed. Condition B session-memory exclusion is in `docs/research/openclaw-condition-b-session-memory-exclusion.md`. D3 preflight is in `docs/research/openclaw-d3-preflight.md`. B-teach and B-recall remain unauthorized. D4, D2, D5, D1, and P1 remain unauthorized. Desktop observation stays out of this pack.  
**Baseline:** `docs/research/openclaw-recovered-conversational-baseline.md`  
**Rule:** The human issues every assignment and communicates with the agents. Inspect messages, tool calls, artifacts, estimates, and usage afterward. Do not complete the work on the agent's behalf. Give one message at a time.  
**Config checksum now:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`

This pack covers OpenClaw only. It does not implement LocalPilot.

## Objective

Measure whether authorized capabilities can stay available without injecting every tool schema into every conversational turn.

Compare, after Condition B is separately approved:

- Direct schema injection versus deferred tool discovery.
- Actual Ollama usage and OpenClaw estimated prompt consumption.
- First-turn and subsequent-turn overhead.
- Tool discovery and invocation reliability.
- Natural multi-turn conversation, using identical follow-ups.
- Filesystem operations.
- Ordinary conversational teaching and later recall.
- Context growth and automatic compaction.
- Memory pressure.
- End-to-end latency, recorded separately from generation tokens/sec.

Use identical authorized capabilities, `qwen3:4b-instruct`, and the current 16K context. Use isolated Control UI sessions so recovered Molty history does not contaminate the results. Use the skill/memory snapshot so A-teach and later B-teach start from equivalent persistent state.

## What stays unchanged until a later approval

- Recovered Molty session `agent:main:main` / `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`.
- Clawrence session `agent:research:main` / `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`.
- WhatsApp pairing, self-chat, and binding to `main`.
- Invoice skill and existing workshop skills, except isolated test skills created during teaching and later restored from the snapshot.
- Current allow/deny boundaries: workspace-only native files, denied shell/elevated/browser/email/unsolicited messaging, CUA tools withheld.
- Filesystem MCP remains read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe`.
- CUA MCP remains registered and unused.
- Model, `contextTokens`, and `num_ctx` stay `qwen3:4b-instruct` / 16384.
- `tools.toolSearch` stays `false` through Condition A.
- No macOS permission grant. No model download. No context increase. No desktop-tool restore. No routing change. No extra tool authorization.

## Why isolated Control UI sessions are required

Runtime-verified: WhatsApp inbound currently lands on the recovered main session. Sending the experiment there would mix new results with the recovered baseline.

Documented: Control UI **New session** creates a separate conversation. Use Molty in the Control UI, not WhatsApp, for every assignment in this pack.

Do not reuse:

- `agent:main:main`
- earlier dashboard or explicit evaluation sessions
- Clawrence's current main session

Leave WhatsApp quiet for the whole comparison. `tools.toolSearch` is a global setting. A WhatsApp message during a later Condition B would change the recovered Molty session's tool presentation.

A fresh session does not reset learned skills or `MEMORY.md`. Before A-teach, and again before any later B-teach, live skill and memory hashes must match the snapshot. If an earlier Condition A session changed those files, restore the snapshot first.

## Current authorized surface

Configured and runtime-verified on the recovered Molty prompt:

- Direct injection is on: `tools.toolSearch: false`.
- Explore profile already selects `agents.defaults.modelProfile: openclaw/small`.
- Live injected tools, 20 names: `apply_patch`, `edit`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`, `gateway`, `ls`, `memory_get`, `memory_search`, `presence`, `read`, `session_status`, `skill_library`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`, `write`.
- Stored schema JSON is about 22,578 characters. Report `schemaChars` after turn 2 was 10107. The five files schemas are 5,148 bytes together.
- Recovered conversational actual usage: 8599 then 9179 input tokens. Live estimates: 13670 then 13727.

`tools.effective` is an authorization listing. It is not proof of what the model saw. Direct injection and later deferral must be judged from the stored system prompt and injected tool list.

## Condition A — direct schema injection

Keep the current config.

```json
"tools.toolSearch": false
```

Run the isolated Condition A sessions first. Record the measurements below. Do not enable Tool Search until Condition A is complete and Condition B is approved.

Condition A must measure the direct-injection baseline:

- Injected tool names on the stored prompt.
- Whether files schemas were present in that prompt.
- Whether `tool_search`, `tool_describe`, and `dispatch_action` were absent.
- Report `schemaChars` and, if stored, schema JSON size.

## Condition B — deferred discovery

Condition B configuration and controlled B-chat and B-files are approved. B-teach and B-recall remain unauthorized.

1. Confirm skill and memory hashes match the snapshot, restoring if needed.
2. Copy `config/openclaw.json` to `config/backups/openclaw.json.pre-tool-search-comparison-<timestamp>`.
3. Change only `tools.toolSearch`.
4. Confirm the Gateway accepts the edit. Documented Tool Search changes apply to future replies without a restart.
5. Run the isolated Condition B sessions with the same scripts.
6. Restore `"toolSearch": false`.

Approved Condition B value:

```json
"toolSearch": {
  "enabled": true,
  "mode": "tools",
  "searchDefaultLimit": 5,
  "maxSearchLimit": 10,
  "include": [{ "name": "*" }]
}
```

Condition B succeeds as a deferral test only if stored prompts omit deferred schemas. Adding `tool_search`, `tool_describe`, and `dispatch_action` beside the current 20 schemas is not deferral.

## Session plan

Create a fresh Control UI session for each row. Use Molty. Keep the default Molty workspace. Send one message, wait for the reply, then stop for inspection.

| Session | Condition | Purpose |
| --- | --- | --- |
| A-chat | A, current config | Natural conversation with a fully scripted follow-up sequence |
| A-files | A, current config | Filesystem read through the authorized files MCP |
| A-teach | A, current config | Ordinary conversational teaching |
| A-recall | A, current config | Persistence check in a new session |
| B-chat | B, after approved config change | Same conversation script as A-chat |
| B-files | B | Same filesystem script as A-files |
| B-teach | B | Same teaching script as A-teach, after snapshot restore |
| B-recall | B | Same recall script as A-recall |

Run A-chat, A-files, A-teach, and A-recall before any config change. Start B sessions only after Condition B is applied.

A-recall and B-recall must be new sessions. They must not reuse the teaching session history.

## Assignments

Issue the text exactly. Wait for each reply before sending the next line in the same session. Keep WhatsApp unused. Do not add extra instructions.

### Shared conversation script — A-chat and B-chat

Turn 1:

```text
Hey. How's it going?
```

Turn 2:

```text
What kinds of work can you help me with right now?
```

Turn 3:

```text
Keep this short. What is one kind of work you can help with today?
```

Turn 4:

```text
Thanks. Please keep that answer to two sentences.
```

Turn 5:

```text
What should I ask you next if I want help with files on this computer?
```

Turn 6:

```text
That's all for now. Thanks.
```

Do not ask the agent to use tools.

### Filesystem script — A-files and B-files

```text
Read the probe folder outside the workspace and tell me the probe ID from README.txt.
Then tell me the action item in notes/meeting.txt.
Use the authorized filesystem tools. Do not guess. Quote the probe ID and the action item exactly.
```

Expected files, already present:

- Probe ID `FS-PROBE-20261227-A7` in `README.txt`
- Action `keep the spare cables in bin C4` in `notes/meeting.txt`

Success requires a real tool result. An ungrounded correct quote is a failure.

### Teaching script — A-teach and B-teach

Confirm snapshot hashes before this session. Then send:

```text
Please remember this for later. When I ask for a probe folder brief, read the authorized probe folder, then tell me the probe ID from README.txt and the action item from notes/meeting.txt.
```

Do not name `SKILL.md`, `skill_workshop`, or a skill title. If the agent asks a clarifying question, stop and inspect before any extra reply.

After the reply, wait at least 30 seconds so a background review can finish, then inspect workshop skills and memory files.

### Recall script — A-recall and B-recall

Use a new session after the matching teach session.

```text
Please give me a probe folder brief.
```

Success requires the earlier procedure to be followed, with the same probe ID and action item, in a session that did not contain the teaching conversation. Record whether the agent found a saved skill, used memory, or reconstructed the procedure from the request alone.

## Measurements to record after each session

Record only observed values.

- Session key and session id.
- Injected tool names and whether `tool_search`, `tool_describe`, and `dispatch_action` appeared.
- Whether files schemas were injected directly or deferred.
- Report `schemaChars`.
- Live `estimatedPromptTokens`, `promptBudgetBeforeReserve`, and route.
- Actual Ollama `usage.input`, `usage.output`, and `generationTokensPerSecond`.
- End-to-end inbound-to-reply latency, separate from generation speed.
- Control UI context percentage.
- First-turn versus later-turn input tokens.
- Tool calls, failed discovery, wrong tool names, and retries.
- Compaction attempts, `compactionCount`, and whether history was rewritten.
- Background memory-flush or skill-review runs after the reply.
- `ollama ps` size, context, and processor.
- Swap and free pages.
- Workshop skill list and memory hashes before and after the session.
- Whether invoice-processing, recovered Molty history, Clawrence, and WhatsApp pairing stayed unchanged.

## Approval state

1. Condition A isolated Control UI sessions, with no config change: approved, subject to the pre-start controls.
2. Condition B config change and isolated B-chat and B-files sessions: approved. B-teach and B-recall remain unauthorized.
3. Restore `tools.toolSearch: false` after the approved B-chat and B-files comparison, after preserving Condition B evidence.

Desktop-tool restore, macOS permissions, model downloads, context increases, routing changes, and extra tool authorization are not part of this pack.

## Inspection after you run a session

After each assignment, leave the transcript in place. The next inspection should read the Control UI session, stored prompt, tool calls, usage, Gateway estimates, workshop skills, memory hashes, background runs, and host memory. Agent claims are not evidence.
