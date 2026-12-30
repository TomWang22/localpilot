# Phase 0B.2 model benchmark

**Status:** genuine local inference measured on 2026-12-25 America/New_York.  
**Model:** `llama3.2:1b`, Q8_0, digest `baf6a787fdffd633537aa2eb51cfd54cb93ff08e28040095462bb63daf552878`.  
**Rule:** unavailable measurements are recorded as unavailable. No response was fabricated.

Host samples include unrelated Chrome and Cursor processes. They are not isolated OpenClaw-only measurements.

## Direct Ollama baseline

Request: non-streaming `POST /api/chat`, prompt `Reply with the single word: ready`, `num_ctx=2048`, `temperature=0`. Actual output both times: `Yes.`

| Measurement | Cold | Warm |
| --- | --- | --- |
| Wall time | 2.184 s | 0.142 s |
| Load duration | 2.033 s | 0.089 s |
| Prompt eval | 32 tokens / 98.4 ms | 32 tokens / 25.7 ms |
| Generation | 3 tokens / 22.5 ms | 3 tokens / 23.9 ms |
| Generation throughput | 133.07 tok/s | 125.51 tok/s |
| Time to first token | unavailable | unavailable |

Loaded size at 2048: 1,647,222,784 bytes, `size_vram` equal to size. Metal offloaded 17/17 layers. KV cache 64 MiB.

## Direct Ollama prompt suite

Same five tasks, `num_ctx=2048`, non-streaming. The first suite turn reloaded after the Control UI probe had used `n_ctx=32768`, so P1 load duration was 1.135 s.

| Task | Wall | Prompt tokens | Output tokens | Generation throughput | Output assessment |
| --- | --- | --- | --- | --- | --- |
| P1 conversation | 1.576 s | 40 | 31 | 105.30 tok/s | Answered; longer than one short sentence |
| P2 instruction | 0.193 s | 35 | 6 | 139.14 tok/s | Failed exact three-word instruction |
| P3 extraction | 0.240 s | 68 | 15 | 123.70 tok/s | Extracted `INV-2048` and `$19.50` |
| P4 structured JSON | 0.288 s | 43 | 21 | 119.44 tok/s | Valid JSON inside a markdown fence |
| P5 turn 2 recall | 0.149 s | 62 | 6 | 134.61 tok/s | Recalled `Riley` |

## OpenClaw 8192 suite

Successful turns used provider `ollama`, model `llama3.2:1b`, `fallbackUsed: false`. OpenClaw injected an 11,326-character system prompt and Tool Search schemas. Time to first token was unavailable because the CLI records were non-streaming JSON.

| Task | Wall | Agent `durationMs` | Input / output | Assessment |
| --- | --- | --- | --- | --- |
| P1 conversation | 4.567 s | 3657 | 3462 / 18 | Tool-shaped JSON, not a sentence |
| P2 instruction | 1.809 s | 1124 | 6391 / 39; last call 2934 / 21 | Failed; one `tool_search` succeeded |
| P3 extraction | 1.784 s | 1091 | 3490 / 34 | Extracted invoice values plus extra sender object |
| P4 structured JSON | 4.073 s | 3369 | 3465 / 231 | Invalid tool-call prose, including JSON comments |
| P5 turn 2 recall | 2.246 s | 1607 | 3572 / 77 | Name not recalled |

Ollama serve times for the first 8192 load and following suite calls:

- 21:14:12 `POST /api/chat` 3.419 s, coinciding with P1c
- 21:14:13 0.367 s and 21:14:14 0.520 s, coinciding with P2c
- 21:14:16 0.954 s, coinciding with P3c
- 21:14:20 3.174 s, coinciding with P4c

P1c wall 4.567 s versus Ollama serve 3.419 s leaves about 1.15 s outside that Ollama request. That remainder includes Gateway work and is not a pure isolated overhead measurement. Direct warm baseline wall was 0.142 s for a much smaller prompt.

Loaded size at 8192: 2,152,114,176 bytes. KV cache 256 MiB. The earlier Control UI probe used `n_ctx=32768` and KV 1024 MiB.

OpenClaw generation throughput for those turns is unavailable. The CLI usage totals are not accompanied by Ollama `eval_duration` in the retained agent JSON.

## Gateway and process resources

| Sample | Gateway RSS | Ollama serve RSS | Runner RSS | Swap used | Memory free | CPU idle |
| --- | --- | --- | --- | --- | --- | --- |
| Pre-Ollama 21:10:26 | not running | not running | not running | 3746.69 / 4096 MB | 43% | 74.41% |
| Post direct baseline 21:11:00 | not running | 71712 KB | 1,379,488 KB | 4020.12 / 5120 MB | 31% | not sampled |
| Gateway ready first start | 850.5 MB at ready | running | running | not resampled at that instant | not resampled | not resampled |
| After 8192 suite 21:14:24 | 844160 KB | 58960 KB | 1,648,000 KB | 5924.56 / 7168 MB | not sampled | Gateway 24.7% |
| Idle 21:16:20 | 185584 KB | 14016 KB | 1,575,456 KB | 5844.56 / 7168 MB | 35% | 80.4% |
| Restart ready | 1028.3 MB at ready | running | running | not resampled at that instant | not resampled | not resampled |
| After Ollama stop 21:19:15 | 909488 KB | stopped | stopped | 5836.56 / 7168 MB | 54% | 77.68% |
| Recheck 21:22:44 | stopped | stopped | stopped | 5812.56 / 7168 MB | not sampled | not sampled |

Gateway startup: first 0B.2 start ready in 7870.6 ms; restart ready in 7339.8 ms. Shutdown completed cleanly in 311 ms, then 160 ms.

GPU utilization percentage was unavailable without privileged sampling. Observed GPU evidence is Metal layer offload and `size_vram`.

## Control UI latencies

Main chat dispatch completed in 8777 ms. Ollama served that turn with `/api/chat` 4.771 s and 2.989 s. Separate conversation dispatch completed in 4428 ms. Ollama served 0.434 s then 3.749 s.

## Failure latency

Ollama-unavailable CLI request: wall 2.769 s, exit 1, `ECONNREFUSED`. No inference occurred.

## Interpretation

Direct Ollama generation for this 1B model was about 105–139 tok/s on the recorded suite. OpenClaw turns were slower because the injected prompt was thousands of tokens and some turns made more than one model call. Connectivity succeeded. Useful operator answers through OpenClaw did not.
