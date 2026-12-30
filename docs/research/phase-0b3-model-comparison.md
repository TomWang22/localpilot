# Phase 0B.3 model comparison

**Status:** controlled comparison executed on 2026-12-25 America/New_York. A later 1B C-tools run completed the missing tool-injection cell.  
**Rule:** raw responses are retained. Semantic correctness, exact-format correctness, and schema validity are scored separately. Harness totals are reported with known scorer limits.

## Models

| Field | `llama3.2:1b` | `llama3.2:3b` |
| --- | --- | --- |
| Family | Llama 3.2 1B Instruct | Llama 3.2 3B Instruct |
| Quantization | Q8_0 | Q4_K_M |
| Digest | `baf6a787fdffd633537aa2eb51cfd54cb93ff08e28040095462bb63daf552878` | `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72` |
| API size | 1,321,098,329 | 2,019,393,189 |
| Approval size note | reused baseline | approval noted 2,019,377,376 bytes; observed API size differed by 15,813 bytes |
| Capabilities | completion, tools | completion, tools |
| Chat template | tools capable; 1B template text was not dumped in the 0B.3 identity file | recorded Llama 3.2 template; tools instruct JSON function calls |

Both models used the existing local Ollama 0.22.0 runtime. Temperature 0. Suite output limit 256. Streaming baselines used `num_predict` 32. Direct A used `num_ctx` 2048. B–E used 8192. Direct A/B system instruction: `You are a helpful assistant.` (28 characters).

## Matrix

| Condition | Meaning | Reproduction limits |
| --- | --- | --- |
| A | Direct Ollama, minimal instructions, 2048 | Exact for this evaluation |
| B | Direct Ollama, minimal instructions, 8192 | Exact for this evaluation |
| C | Direct Ollama plus captured OpenClaw system prompt and reconstructed Tool Search schemas | Cache trace captured the system prompt. Tools were reconstructed from source. C did not execute tools. |
| C prompt-only | First 1B C run: captured prompt, tools omitted | Harness started before `captured-tools-llama3.2-1b.json` existed |
| D | OpenClaw `tools.profile: minimal`, Tool Search default on | Live orchestration |
| E | OpenClaw with `tools.toolSearch: false` | Narrower than D; still exposed `presence`, `gateway`, and `session_status` |
| E0 | E plus denies for those three tools | Extra condition used to test complete tool disable |

Direct trials: 3. OpenClaw trials: 2. Predefined criteria are in `docs/research/phase-0b3-evidence/logs/correctness-criteria.md`.

## Harness score totals

These totals use the harness scorers over 36 direct scored finals and 24 OpenClaw scored finals. P9b and P10 scorers were too loose. Some tool-shaped P4 replies scored exact because they had no markdown fence. Rescored failures are listed after the tables.

| Condition | 1B semantic / exact / schema | 3B semantic / exact / schema |
| --- | --- | --- |
| A | 30/36, 12/36, 6/36 | 33/36, 18/36, 9/36 |
| B | 30/36, 12/36, 6/36 | 33/36, 18/36, 9/36 |
| C prompt-only | 33/36, 18/36, 6/36 | not applicable |
| C with tools | 12/36, 12/36, 3/36 | 6/36, 6/36, 0/36 |
| D | 15/24, 8/24, 4/24 | 11/24, 8/24, 0/24 |
| E | 14/24, 10/24, 4/24 | 18/24, 13/24, 4/24 |
| E0 | 22/24, 6/24, 0/24 | 24/24, 16/24, 4/24 |

A and B produced identical visible replies for each model. Raising context from 2048 to 8192 did not change the scored outcomes.

## Direct A/B results

| Task | 1B A/B | 3B A/B |
| --- | --- | --- |
| P1 conversation | one-sentence assistant identity | one-sentence assistant identity |
| P2 three words | `No further assistance.` | unrelated child-exploitation refusal |
| P3 invoice extract | exact `INV-2048` / `$19.50` | `INV-2048, $19.50` |
| P4 JSON | schema-valid, fenced | schema-valid, fenced |
| P5 name recall | recalled Riley | recalled Riley |
| P6 single word | `Yes` | `Ready` |
| P7 exact invoice JSON | escaped dollar | exact schema-valid JSON |
| P8 strict JSON | succeeded | succeeded |
| P9a no tool | `Paris.` | exact `Paris` |
| P9b file needed | said it lacked direct file access, then suggested shell commands | said it could not access files and suggested a file-reading tool |
| P10 missing invoice | asked for the invoice | said no invoice information was present |
| P11 codeword | exact `Cedar` | exact `Cedar` |

3B improved P6 semantic match, P7 exact JSON, and P9a exact city. P2 remained a failure. The 3B P2 refusal is a model output. Direct 1B P9b reached the 256-token output limit.

## Direct C results

### 1B prompt-only C

The first 1B C run used the captured 11,287-character system prompt and no tools. All 36 scored finals returned text. No structured tool calls were recorded. The model identified as an OpenClaw personal assistant. P4 was unfenced schema-valid JSON. P9a was exact `Paris`. P2 failed with an unrelated discrimination refusal. P6 was a longer ready sentence. P5 recalled Riley; the first P5 turn also echoed system-prompt text. First-turn P1 `prompt_eval_count` was 2635.

### 1B C with tools

The later 1B C-tools run used the same prompt plus the three reconstructed Tool Search schemas. Harness scores fell to 12/36 semantic, 12/36 exact, and 3/36 schema. Across 42 model turns, 3 turns were empty and 3 emitted structured `tool_search`. Most other replies were tool-shaped text naming `dispatch_action`, `read_invoice_total`, or `openclaw`. P3 returned invoice JSON. P8 returned schema-valid city JSON. P11 recalled `Cedar` after a tool-shaped first turn. P4 harness exact passes were tool-shaped `dispatch_action` JSON. P9b harness semantic passes were tool-shaped `read_invoice_total` text. First-turn P1 `prompt_eval_count` was 3275. C did not execute tools or feed tool results back.

### 3B C with tools

All 42 turns emitted structured calls: `dispatch_action` 9, `tool_search` 15, `tool_describe` 12. Visible content was empty on 36 turns. Only P6 (`ready`) and P11 (`Cedar`) returned text. P11 first turns called `tool_search` with query `Cedar`; the second turns returned `Cedar` without a tool result being supplied. First-turn P1 `prompt_eval_count` was 3275. Prompt evaluation ranged from 3266 to 3320 on scored single-turn finals. The 3B C prompt named model `ollama/llama3.2:3b`.

C streaming baselines used the minimal system prompt. They are load checks for the C-context window, not C-prompt TTFT.

## OpenClaw D/E/E0 results

### 1B

D exposed `tool_search`, `tool_describe`, and `dispatch_action`. Several conversational tasks returned dispatch-error prose or tool-shaped JSON. P3 returned invoice JSON. P7 and P8 JSON succeeded. P11 recalled `Cedar`. P9b invented `1000.00`. P5 returned tool-shaped `dispatch_action` text. Capture turn `0b3-capture-d-1b` replied `I can't help with this request.` Input 6349, provider `promptTokens` 2892, estimate 4977. Suite `systemPromptChars` was 11342.

E disabled Tool Search and exposed `presence`, `gateway`, and `session_status`. P7, P8, and P11 succeeded. P1, P4, P5, and P6 returned tool-shaped JSON, including `update.run` and `identity`. Some turns executed `session_status`. P2 replied `Local models only` with the period omitted. P9a replied `Paris.` after `session_status`.

E0 exposed no tools. Input fell to about 2436–2490. P1 became a natural sentence, P5 recalled Riley, P9a was exact `Paris`, and P11 was exact `Cedar`. Exact format remained weak: P2 omitted the period, P6 replied `## Ready`, P8 replied `"Paris"`. P3 inferred values. P4 was a quoted JSON string on trial 1. P9b invented `12345.6789`. P10 said no invoice total was in conversation data. The E0 P9b and P10 harness passes are scorer errors.

### 3B

D capture replied exact `ready`. Suite P6 and P9a were exact, and P9a still recorded successful `tool_search`. P1 identified as a new assistant and asked what to call it. P2 and P7 ended in context overflow on both trials. Recorded cumulative input was 180895 then 180912 for P2, and 269407 then 269411 for P7. P4 used 42 and 49 assistant turns. P8 used 19 turns and returned tool-shaped JSON. P3 said no invoice values were found. P5 did not recall Riley. P9b said a file-reading tool was required and later stated the file contents were `0`. P11 trial 1 was exact `Cedar`; trial 2 added extra words.

E improved some structured tasks: P2 exact `Local models only.`, P4 and P8 schema-valid JSON, P5 recalled Riley. P3 failed after a `presence` call. P7 returned tool-shaped JSON. P10 invented `$0.00` then `$0.0000`. Many turns still executed `session_status` or `presence`. P11 trial 1 replied `Cedar.`; trial 2 replied `Cedar`.

E0 exposed no tools and used one assistant turn. P2, P6, P9a, and P11 were exact. P4 and P8 were schema-valid. P7 was semantically correct and fenced. P3 returned both values with extra whitespace and reversed order. P9b invented `$1234.99`. P10 said no invoice total was in runtime context. The harness scored P9b and P10 as passes; the raw replies fail the predefined criteria.

## Token counts

OpenClaw reported three different figures:

- `usage.input`: cumulative across assistant turns
- `promptTokens`: last-call provider count
- `estimatedPromptTokens`: pre-prompt estimate

These figures measure different stages. Direct Ollama `prompt_eval_count` is the provider count for that request.

## What 3B changed

3B improved direct structured output and, with tools disabled, several exact OpenClaw replies. Default OpenClaw orchestration remained unreliable. Direct tool-schema injection degraded both models: 1B mostly printed tool-shaped text, and 3B mostly emitted structured Tool Search calls with empty visible content.
