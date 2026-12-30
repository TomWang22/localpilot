# Phase 0B.3 resource observations

**Status:** measured on the existing Apple Silicon host, 2026-12-25 America/New_York.  
**Rule:** host samples include unrelated Chrome and Cursor processes. They are not isolated OpenClaw-only measurements.

A later verification restart of loopback Ollama recorded Metal compute name `Apple M2 Pro`.

## Preflight

Recorded at 21:39:42 EST, before Ollama or Gateway start:

- memory free 53%
- swap 5692.56 / 7168.00 MB
- disk available 49 GiB
- ports `11434` and `18791` free
- no evaluation Ollama or Gateway process
- `llama3.2:1b` and `llama3.2:3b` already installed
- `~/.openclaw` absent

Abort criteria were written before start: free below 15% on two samples, swap above 6800 MB and free below 20%, load above 40, disk below 10 GiB, loopback health unresponsive for more than 60 seconds, or more than one model or request.

A later C-tools verification preflight at 23:19:23 EST recorded free 58%, swap 8046.81 / 9216.00 MB, disk 47 GiB, and free ports.

## Loaded size and KV cache

| Model | `num_ctx` | API loaded size | Metal layers | KV cache |
| --- | --- | --- | --- | --- |
| 1B | 2048 | 1,647,222,784 | 17/17 | 64 MiB |
| 1B | 8192 | 2,152,114,176 | 17/17 | 256 MiB |
| 3B | 2048 | 2,515,380,224 | 29/29 | 224 MiB |
| 3B | 8192 | 3,395,661,824 | 29/29 | 896 MiB |

One model and one inference request were used at a time. `OLLAMA_MAX_LOADED_MODELS=1` and `OLLAMA_NUM_PARALLEL=1`. Load excerpts are in `docs/research/phase-0b3-evidence/logs/ollama-load-excerpts.txt`. The later C-tools run loaded only `llama3.2:1b` at 2,152,114,176 bytes and context 8192.

## Direct latency

Streaming baseline prompt: `Reply with the single word: ready`. Streaming `num_predict` was 32.

| Run | Output | Wall | TTFT | Load | Prompt eval | Generation |
| --- | --- | --- | --- | --- | --- | --- |
| 1B A cold | `Yes` | 2.255 s | 2.245 s | 2.118 s | 38 tokens / 94.6 ms / 401.64 tok/s | 2 tokens / 10.6 ms / 188.13 tok/s |
| 1B A warm | `Yes` | 0.125 s | 0.114 s | 0.095 s | 38 tokens / 17.0 ms / 2233.15 tok/s | 2 tokens / 11.0 ms / 181.68 tok/s |
| 1B B first | `Yes` | 1.110 s | 1.101 s | 0.976 s | 38 tokens / 108.7 ms / 349.45 tok/s | 2 tokens / 9.9 ms / 202.55 tok/s |
| 3B A cold | `Ready` | 2.511 s | 2.497 s | 2.309 s | 38 tokens / 168.7 ms / 225.24 tok/s | 2 tokens / 15.3 ms / 130.67 tok/s |
| 3B A warm | `Ready` | 0.120 s | 0.106 s | 0.089 s | 38 tokens / 14.5 ms / 2611.77 tok/s | 2 tokens / 13.9 ms / 143.74 tok/s |
| 3B B first | `Ready` | 1.654 s | 1.639 s | 1.455 s | 38 tokens / 165.0 ms / 230.28 tok/s | 2 tokens / 15.5 ms / 128.95 tok/s |

C stream files used the minimal system prompt, so they are not C-prompt TTFT measurements. OpenClaw TTFT was not instrumented. OpenClaw generation throughput is unavailable from the retained CLI JSON.

## Process memory

| Sample | Ollama serve RSS | Runner RSS | Gateway RSS |
| --- | --- | --- | --- |
| After 1B A/B | 80,400 KB | 1,653,616 KB | not sampled in that file |
| After 1B D | not sampled in that file | not sampled in that file | 689,520 KB |
| After 3B OpenClaw tools | 54,144 KB | not sampled in that file | 639,120 KB |

API loaded size and process RSS are different measurements. A dedicated pre-shutdown process-RSS sample was not retained. The later C-tools verification did not resample process RSS.

## Host pressure

| Sample | Free | Swap used / total |
| --- | --- | --- |
| Preflight 21:39:42 | 53% | 5692.56 / 7168 MB |
| After 1B A/B 21:46:02 | 34% | 5668.56 / 7168 MB |
| After 1B C 22:47:59 | 28% | 7037.81 / 8192 MB |
| After 3B A/B 22:57:29 | 24% | 7976.88 / 9216 MB |
| After 3B D 23:07:05 | 27% | 8508.50 / 9216 MB |
| After 3B E 23:10:03 | 29% | 8639.00 / 9216 MB |
| Pre-shutdown 23:13:01 | 31% | 8510.94 / 9216 MB |
| After original shutdown 23:13:12 | 56% | 8502.94 / 9216 MB |
| C-tools preflight 23:19:23 | 58% | 8046.81 / 9216 MB |
| After 1B C-tools 23:20:10 | 41% | 8046.81 / 9216 MB |

Abort samples after the original run and the C-tools verification: 416. Minimum free 23%. Maximum swap used 8671 MB. The combined swap-and-free abort condition never fired. Disk stayed at or above 47 GiB. Load stayed below 13.

Swap total grew from 7168 MB to 8192 MB by 22:47:59, then to 9216 MB by 22:57:29. The host remained responsive. Unrelated applications stayed running.

## Orchestration cost

Unmatched direct and OpenClaw latencies measure different workloads.

- Direct A/B requests were one model call with a 28-character system instruction.
- Direct C with tools used one model call and a much larger prompt. 1B C-tools P1 trial 1 wall time was 4.148 s, including cold load.
- OpenClaw D/E turns often used two assistant turns because tools were called.
- 3B D P4 used 42 or 49 assistant turns.
- E0 turns used one assistant turn. Sampled 3B E0 P1/P6/P9a wall times were 2.018 s, 1.300 s, and 1.249 s.
- Extra model-call cost is separable from a single local completion. Gateway CPU outside the model was not isolated.

## Network and security regression

Loopback listeners remained `127.0.0.1:11434` and `127.0.0.1:18791` / `[::1]:18791`. PID-scoped sockets at 23:12:56 EST showed only loopback TCP for the Gateway, Ollama serve, and the model runner. The later C-tools restart listened on `127.0.0.1:11434` with cloud disabled.

Scheduler still ran:

```text
21:46:27 [scheduler] running update.check
21:46:27 [scheduler] running update.remote-model-catalog
21:51:12 [scheduler] running maintenance:telemetry
22:57:51 [scheduler] running update.check
22:57:51 [scheduler] running update.remote-model-catalog
22:58:28 [scheduler] running maintenance:telemetry
```

ClawHub snapshot `saved_at` advanced from the pre-0B.3 value `2026-12-26T02:18:11.316Z` to `2026-12-26T03:57:56.238Z`. Complete offline isolation is not claimed.

`~/.openclaw` remained absent. Cloud providers and messaging accounts stayed disconnected. npm audit findings were left unchanged.

## Shutdown

Gateway stopped at 23:13:11 EST. Port `18791` was free. The first shutdown sample still listed Ollama PID 41740. Recheck at 23:13:16 EST found both ports free and no evaluation Ollama or Gateway process.

The later C-tools verification started loopback Ollama at 23:19:24 EST and stopped it at 23:20:22 EST. Recheck at 23:20:24 EST found both ports free, no evaluation processes, and absent `~/.openclaw`. The restored evaluation config still named primary model `ollama/llama3.2:1b` with unset `tools.toolSearch`.
