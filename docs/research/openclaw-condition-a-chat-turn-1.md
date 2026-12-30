# OpenClaw Condition A-chat turn 1

**Status:** Re-inspected 2026-12-27 America/New_York after the operator confirmed the Control UI tooltip. Condition A remains on the current config. Condition B remains unapproved. No config change, runtime patch, Tool Search enablement, recovered-session reset, desktop-tool restore, permission grant, model download, context increase, routing change, or extra tool authorization was applied. No assignment was issued.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26105.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**A-chat session:** `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`  
**Run id:** `dc478881-f90a-4298-98dd-dff3a6fb9632`  
**Skill/memory snapshot:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/skill-memory-pre-condition-a-20261227T194046`  
**Parent records:** `docs/research/openclaw-condition-a-prestart-controls.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`, `docs/research/openclaw-recovered-conversational-baseline.md`

This record covers OpenClaw only. It does not implement LocalPilot.

## Evidence labels

- **Runtime-verified:** a command, log, transcript, trajectory, Gateway RPC, Ollama serve log, or hash executed on this Mac.
- **Operator-reported:** Control UI tooltip values supplied by the human operator. This inspection did not independently screenshot the tooltip.
- **Source-inspected:** research clone or installed runtime source.
- **Documented:** installed OpenClaw docs or the approved assignment pack.
- **Reconstructed:** computed from stored usage, durations, and timestamps.
- **Unavailable:** the requested measurement was not present in stored diagnostics or logs.
- **Unresolved:** observed, with the remaining gap stated.

## Isolation

Runtime-verified at 20:27:

| Item | Observed state |
| --- | --- |
| A-chat session key | `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` |
| A-chat session id | `4d5bad4b-3d38-4839-949a-7bc654a40510` |
| A-chat run id | `dc478881-f90a-4298-98dd-dff3a6fb9632` |
| Display name | `Hey Hows It Going` |
| Created via / provider | `operator` / `webchat` |
| Status | `done` |
| Transcript | user seq 1 at 20:04:19.958, assistant seq 7 at 20:05:08.922, max seq 7 |
| User text | `Hey. How's it going?` |
| Assistant text | `Hey! Good, thanks — just checking in. Everything’s running smoothly here. How can I help you today? 🦞` |

`chat.history` contains those two messages only. Trajectory `context.compiled` has `messages: []`. This is the isolated Condition A-chat session.

Preserved surfaces, runtime-verified:

- Recovered Molty session remains `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1` on `agent:main:main`, status `done`, transcript max seq 115, last update 19:24:54.
- Clawrence remains `84eb5e74-baea-4f5b-ade7-94902bd1b5b5`, status `done`, transcript max seq 79.
- Config checksum unchanged. `tools.toolSearch` remains `false`. Model remains `qwen3:4b-instruct`. `contextTokens` and `num_ctx` remain 16384.
- Molty `alsoAllow` still includes the five files tools and excludes CUA tools. Global deny still covers `exec`, `process`, browser, computer, nodes, and message.
- Filesystem MCP remains registered read-only against `/Users/tom/localpilot-upstream/openclaw-fs-probe`. CUA MCP remains registered.
- WhatsApp remains enabled and bound to `main`. After host-thaw reconnects at 20:02, 20:16, and 20:24, the Gateway logged that it was listening for WhatsApp inbound messages. Pairing was not modified. No WhatsApp message entered the recovered session during this turn.
- Invoice skill remains the only live workshop skill.

## Control UI tooltip versus exact provider counts

Operator-reported tooltip:

| Tooltip field | Reported value |
| --- | --- |
| Time | December 27, 2026, 8:05 PM EST |
| Worked for | 49 seconds |
| Input | approximately 8.8k tokens |
| Output | 27 tokens |
| Generation | 39 tokens/sec |
| Context utilization | 54% |
| Model | `qwen3:4b-instruct` |

Runtime-verified exact counts from transcript usage, trajectory `model.completed`, Gateway `chat.history`, and the session entry:

| Measurement | Exact value |
| --- | ---: |
| Ollama input / `prompt_eval_count` | 8791 |
| Ollama output | 27 |
| Total | 8818 |
| `generationTokensPerSecond` | 39.00422913755552 |
| `contextUsage.promptTokens` | 8791 |

Reconstructed: `8791 / 16384 = 53.656%`, which rounds to the operator-reported 54%. The recovered baseline previously matched Control UI percentages to the same actual-usage ratio: 52% and 56% for 8599 and 9179 tokens.

The rounded UI input figure is not the experimental token count. Use 8791.

## Context, estimate, schemas, and headroom

Runtime-verified admission at 20:04:44.246: `route=compact_only`, `estimatedPromptTokens=13926`, `promptBudgetBeforeReserve=12288`. Session `contextBudgetStatus` records `shouldCompact: true`, `remainingPromptBudgetTokens: 0`, `overflowTokens: 1638`, `reserveTokens: 4096`, `source: pre-prompt-estimate`, `messageCount: 0`.

| Measurement | A-chat turn 1 | Recovered 19:23 | Recovered 19:24 |
| --- | ---: | ---: | ---: |
| Actual Ollama input | 8791 | 8599 | 9179 |
| Actual output | 27 | 23 | 29 |
| Live estimate | 13926 | 13670 | 13727 |
| Estimate / actual | 1.58 | 1.59 | 1.50 |
| Actual share of 16384 | 53.7% | 52.5% | 56.0% |
| Actual headroom to 16384 | 7593 | 7785 | 7205 |
| Actual headroom to hard limit 14336 | 5545 | 5737 | 5157 |
| Estimated remaining to hard limit | 410 | 666 | 609 |
| Estimated remaining prompt budget | 0 | 0 | 0 |
| System prompt chars | 13575 | 13576 | 13576 |
| Runtime context chars | 4232 | 2037 | not re-read this turn |
| Current-turn prompt chars | 20 | 40 | not re-read this turn |

The isolated Control UI turn used 192 more input tokens than recovered WhatsApp turn 1. Stored Control UI runtime context is 4,232 characters against 2,037 on the recovered WhatsApp turn. System prompt hashes also differ: A-chat `b21e82bfc71d223559fc5f20b4f9b2f650867a430648086f5c4a7ffbb155dd99`, recovered `4e813233159fe17c1739fb8b108485d0310b87a09a07ee46b3ef559cd05a3ba3`. Those stored differences are the measured surface change. A token-by-token attribution of the 192-token gap was not reconstructed.

Stored prompt, Condition A direct injection:

- 20 injected tools: `apply_patch`, `edit`, `files__get_file_info`, `files__list_directory`, `files__read_file`, `files__read_text_file`, `files__search_files`, `gateway`, `ls`, `memory_get`, `memory_search`, `presence`, `read`, `session_status`, `skill_library`, `skill_workshop`, `skills_read`, `web_fetch`, `web_search`, `write`.
- Files schemas were injected directly.
- `tool_search`, `tool_describe`, and `dispatch_action` were absent.
- No CUA tool names were present.
- Report `schemaChars` 10107. Compiled `{name, description, parameters}` JSON is 22,578 characters.
- Report files `schemaChars`: `files__get_file_info` 280, `files__list_directory` 268, `files__read_file` 544, `files__read_text_file` 544, `files__search_files` 888. Sum 2524. The five files schemas are 5,013 bytes together.
- Other report `schemaChars` include `skill_library` 1324, `skill_workshop` 1062, `web_search` 991, `presence` 990.
- Skills report: `promptChars` 2120, 25 entries, including `invoice-processing`.
- Trajectory `session.started` recorded `toolCount: 20`, `clientToolCount: 0`.

Gateway `tools.effective` lists 18 policy tools, including the five `files__*` tools. The live prompt also injected `skill_library` and `skills_read`. Direct injection is judged from the stored prompt.

No tool call occurred. Trajectory `toolMetas` is empty.

## Compaction

Runtime-verified:

- Admission used `route=compact_only` because estimate 13926 exceeded 12288.
- Trajectory `compactionCount` is 0. `timedOutDuringCompaction` is false.
- Session `memoryFlush.compactionCount` is 0.
- Transcript max seq remains 7. History was not rewritten.
- No auto-compaction start, complete, or failed line was logged for run `dc478881-f90a-4298-98dd-dff3a6fb9632`.

The request still reached Ollama and succeeded. Source-inspected `request-boundary-compaction.ts` can skip compaction when the estimated request plus reserved output still fits the window. That skip matches the recovered baseline.

OpenClaw's estimated remaining prompt budget was 0. Actual remaining headroom was 7,593 tokens before 16384. Conservative estimation is still the tighter gate.

## Latency breakdown

Operator-reported Control UI work time is 49 seconds. Reconstructed inbound-to-reply is 48.964 s from user transcript 20:04:19.958 to assistant transcript 20:05:08.922. Those two figures agree at whole-second resolution.

Generation of 27 tokens at 39.004 tok/s is 0.692 s. That accounts for well under one second of the 49 s.

### Gateway admission and queueing

Runtime-verified from the slow chat-send line at 20:04:44.262:

- `ack=47ms`
- `runAdmission=0ms`
- `detail.dispatch.admission_wait=0ms`
- `admission.laneMs=0`
- `admission.writerMs=4.94`
- `admission.placementMs=1.11`

Queue wait was negligible. The chat-send line itself covers startup through model-call dispatch, not the later 24.5 s provider call.

### Prompt construction and Git assembly

Runtime-verified:

- User transcript 20:04:19.958.
- Transcript seq 2 through 6 were written between 20:04:44.195 and 20:04:44.283.
- Context assembled 20:04:44.243, milestone `totalMs=23674`.
- Slow Git `checkout.baseline` completed 20:04:43.910, duration 23,834 ms. Slowest command `ls-files` 23,557 ms, termination `output-limit`.
- `detail.reply.capture_session_diff_baseline=23883ms`.
- `detail.reply.ensure_skill_snapshot=469ms`.
- `detail.attempt.system-prompt=19ms`.
- `detail.attempt.history=35ms`.
- `detail.attempt.bootstrap=118ms`.

The first ~24 s of the turn was context assembly, dominated by Git `ls-files`. Recovered WhatsApp turn 1 had the same shape: Git `checkout.baseline` 21,738 ms and context assembly `totalMs=21509`.

### MCP discovery and initialization

Runtime-verified from the same chat-send line:

- `detail.attempt.bundle-tools=14ms`
- `detail.attempt.bundle-tools.mcp-acquire=1ms`
- `detail.attempt.bundle-tools.mcp-config=1ms`
- `detail.attempt.bundle-tools.mcp-materialize=9ms`

MCP setup was not a material part of the 49 s.

### Context-budget checks

Runtime-verified: admission logged at 20:04:44.246, 3 ms after context assembly. A separate budget-check duration was not stored. Compaction did not run.

### Memory flush or compaction during the visible turn

Runtime-verified: no flush or compaction ran before the assistant reply. The flush started after the reply. See background activity below.

### Ollama model loading

Runtime-verified from the live Ollama serve log:

- Last prior `/api/chat` completed at 19:25:32.
- Serve config records `OLLAMA_KEEP_ALIVE:5m0s` and `OLLAMA_NUM_PARALLEL:1`.
- At 20:04:20.702 Ollama began loading `Qwen3 4B Instruct 2507`.
- Runner started in 2.99 s at 20:04:23.702.
- Load allocated about 5.0 GiB total, including 2.2 GiB KV cache at `KvSize:16384`.
- System memory at load: 16.0 GiB total, 5.2 GiB free, 0 B free swap.

This session start was a cold model load. The load overlapped Git assembly and finished about 20 s before the conversational provider call. Load time was therefore mostly hidden from the later conversational `/api/chat`, not added on top of the 24.5 s call.

Recovered WhatsApp turn 1 also cold-loaded: runner start 19:22:49.957, `llama runner started in 2.69 seconds` at 19:22:52.649, then a 26.720 s `/api/chat` completing at 19:23:16.

A separate `/api/chat` completed at 20:04:24 in 3.745 s. That call includes the cold load. The A-chat session display name is `Hey Hows It Going`. Source-inspected `dashboard-session-title.ts` generates dashboard titles with a model call from the first user message. The request body of the 20:04:24 call was not captured, so title-generation attribution is consistent with the display name and timing, and is not request-body verified. Title-call token usage is unavailable. No audited `agent.run` exists for that interval.

At the 20:27 inspection, `ollama ps` showed no loaded model. The later A-chat turn 2 will therefore be a cold load unless the model is loaded again first. That is a measurement condition, not a config change.

### Prompt evaluation, time to first token, and generation

Runtime-verified conversational provider call:

- `model_call_started` 20:04:44.309
- Ollama `/api/chat` completed 20:05:08, duration 24.543 s
- Assistant diagnostics `processingMs=24431.300794`
- `generationTokensPerSecond=39.00422913755552`

Source-inspected installed `applyOllamaTerminalTiming`: `processingMs` is `(prompt_eval_duration + eval_duration) / 1e6`. `load_duration` is not included. `generationTokensPerSecond` is output tokens divided by `eval_duration`.

Reconstructed from those stored values:

| Component | A-chat turn 1 | Recovered 19:23 | Recovered 19:24 |
| --- | ---: | ---: | ---: |
| `processingMs` | 24431 | 23860 | 3396 |
| Generation duration | 0.692 s | 0.632 s | 0.835 s |
| Prompt evaluation | 23.739 s | 23.228 s | 2.561 s |
| Ollama `/api/chat` wall | 24.543 s | 26.720 s | 3.590 s |

Time to first token is unavailable. No first-token timestamp was stored in the transcript, trajectory, or Gateway logs. `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored separately. Cache telemetry is `unavailable`, and `cacheRead` is 0, so a KV-cache hit cannot be confirmed from OpenClaw usage.

The recovered second turn completed in about 4.4 s inbound-to-reply because both assembly and prompt evaluation were much shorter. Recovered turn 2 prompt evaluation reconstructed at 2.561 s, against 23.2 s on recovered turn 1 and 23.7 s on A-chat turn 1. That is the main measured reason the second recovered turn was faster. Whether A-chat turn 2 will show the same warm-prefill drop is still unmeasured, and the model is currently unloaded.

### Response delivery

Runtime-verified:

- Assistant message timestamp 20:05:08.919
- Assistant transcript 20:05:08.922
- Trajectory `model.completed` 20:05:08.953
- Run finished 20:05:08.968

Delivery from provider completion to stored transcript was a few milliseconds. The Control UI 49 s figure matches inbound-to-reply, not generation speed.

During the model call, Control UI `sessions.diff` polls repeatedly took about 2.0 s of Git time. Those polls overlapped the provider call. Whether they delayed token generation is unresolved.

## Background activity

Runtime-verified after the reply, rechecked at 20:27:

| Item | Observation |
| --- | --- |
| Flush run | `8eab8e65-4180-4654-8f3b-da59009fb307` |
| Session key | `agent:main:internal-session-effects:8eab8e65-4180-4654-8f3b-da59009fb307-98410e0fb4c9b64d` |
| Start / finish | 20:05:09.172 / 20:05:10.980 |
| Duration | 1.808 s |
| Admission estimate | 13696, `route=compact_only` |
| Ollama `/api/chat` | 1.793 s, completed 20:05:10 |
| Session `memoryFlush` | `{kind: succeeded, compactionCount: 0}` |
| Audited tool calls | none |
| Persistent file changes | none |
| Skill experience review | none |

No `[memory-flush]` log line was present for 20:05. Attribution follows the recovered 19:23 pattern plus `memoryFlush.kind = succeeded`. Flush token counts are unavailable. The A-chat transcript gained no event after seq 7.

The last audit row remains the flush finish at 20:05:10.980. No later detached run was recorded through 20:27. The 20:05:39 activity was Git `sessions.diff`, not a review. The 20:04:24 `/api/chat` occurred before the conversational reply, not after it.

No background task is running now. Snapshot restore is not required. A later flush or review could occupy Ollama because `OLLAMA_NUM_PARALLEL` is 1. That did not happen after this greeting. Documented skill-review timing remains 30 s idle after the iteration threshold; this greeting is one conversational iteration.

## Skill and memory snapshot comparison

Runtime-verified at 20:27 against the pre-Condition-A snapshot. All eight hashes matched. File mtimes remain earlier than this turn. No extra live workshop or memory files were present. Nothing was restored.

## Host state

Runtime-verified:

- Turn window: Ollama load reported 5.2 GiB free system memory and 0 B free swap.
- 20:06 to 20:08 inspections: `qwen3:4b-instruct` loaded, 5.3 GB, 100% GPU, context 16384.
- 20:27 inspection: `ollama ps` empty; swap 3280.69 MB used of 4096 MB; memory free percentage 73%.
- Host freezes: about 529 s ending 20:02:09, then later stalls at 20:16 and 20:24. WhatsApp reconnected. The A-chat transcript was unchanged.

## Broader objective notes from this turn

This greeting succeeded as natural conversation. Capability availability remained the full 20-tool surface, including files schemas, at an actual cost of 8,791 tokens. The user-visible 49 s wait was mostly Git assembly plus first-turn prompt evaluation, not generation speed and not MCP setup. Persistent learning did not change: no skill or memory write occurred, and no review ran after one conversational iteration. Hardware cost is material: 16K KV cache about 2.2 GiB, model resident about 5.0 GiB while loaded, swap already in use, and keep-alive expiry unloads the model within minutes.

## Unresolved questions

- Time to first token is unavailable.
- Separate Ollama `load_duration`, `prompt_eval_duration`, and `eval_duration` were not stored.
- The 20:04:24 `/api/chat` is consistent with dashboard title generation, but the request body and token usage were not captured.
- Whether concurrent `sessions.diff` Git polls delayed prompt evaluation is unresolved.
- The 192-token gap versus recovered WhatsApp turn 1 is not fully attributed.
- A-chat turn 2 warm-prefill behavior is not yet measured. The model is currently unloaded.
- Later turns may still trigger a skill review after the documented iteration threshold.

## Next step

A-chat turn 1 is recorded. Rechecked at 20:34: the session still contains only the greeting and reply. Keep later A-chat turns in this same session. The next scripted Control UI message remains turn 2 from the assignment pack. The human issues that message. Preserve the identical script for Condition B. Broader software-operator findings are in `docs/research/openclaw-general-software-operator-architecture.md`. Capability composition is in `docs/research/openclaw-capability-composition-investigation.md`. Do not enable Tool Search, reset the recovered session, restore desktop tools, grant permissions, download models, or increase context. Condition B remains unapproved.
