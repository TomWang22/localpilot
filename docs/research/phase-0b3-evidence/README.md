# Phase 0B.3 evidence

Sanitized command records, actual prompt outputs, and host measurements for Phase 0B.3. Gateway tokens, cloud credentials, and personal data are omitted.

Live evaluation files remain under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/logs/phase-0b3/`. The copies in `logs/` are the product-tree record.

| File | Contents |
| --- | --- |
| `commands.md` | Reproducible isolated commands |
| `logs/correctness-criteria.md` | Predefined semantic, exact-format, and schema criteria |
| `logs/abort-criteria.txt` | Resource-abort criteria defined before execution |
| `logs/preflight.txt` | Host, disk, swap, ports, and installed models before start |
| `logs/ollama-identity.txt` | Loopback listen, installed models, digests, and chat template |
| `logs/benchmark-summary.json` | Structured scores extracted from the original raw suites; the later 1B C-tools scores are in `direct-llama3.2-1b-C-tools-suite.json` |
| `logs/direct-*-suite.json` | Direct Ollama A/B/C trials |
| `logs/direct-llama3.2-1b-C-prompt-only-suite.json` | First 1B C run; captured prompt only, tools omitted |
| `logs/direct-llama3.2-1b-C-tools-suite.json` | Later 1B C run with captured prompt and reconstructed tools |
| `logs/direct-*-stream-*.json` | Direct streaming TTFT and throughput samples |
| `logs/openclaw-*-suite.json` | OpenClaw D/E/E0 trials |
| `logs/tools-direct-*.json` | Direct Ollama tool-calling baseline |
| `logs/tools-openclaw-*.json` | OpenClaw workspace-only `read` experiments |
| `logs/captured-system-prompt-*.txt` | Cache-trace system prompts |
| `logs/captured-tools-*.json` | Source-reconstructed Tool Search schemas used for condition C |
| `logs/openclaw.json.*.json` | Sanitized evaluation configs; token is a SecretRef |
| `logs/host-*.txt` | Host memory, swap, and loaded-model samples |
| `logs/network-scoped.txt` | PID-scoped Gateway and Ollama sockets |
| `logs/shutdown-*.txt` | Ports released after shutdown |
| `logs/ollama-load-excerpts.txt` | Ollama listen, Metal offload, context, and KV-cache lines |
| `logs/scheduler-excerpts.txt` | Gateway scheduler update and telemetry lines |
| `logs/catalog-snapshot.txt` | ClawHub plugin-catalog snapshot after 0B.3 |
| `logs/rt09-cache-trace-excerpts.txt` | Sanitized RT-09 tool-call and tool-result excerpts |
| `logs/c-tools-preflight.txt` | Host state before the later 1B C-tools verification |
| `logs/c-tools-shutdown.txt` | Ports released after the later 1B C-tools verification |

Execution window: 2026-12-25 21:39–23:13 America/New_York. There was an idle Gateway interval after the first 0B.3 start until later capture work resumed. A later documentation-time verification reran 1B condition C with tools from 23:19 to 23:20 EST and then stopped Ollama again.

The OpenClaw suite JSON retains the CLI `--json` payload. That payload includes evaluation workspace paths. It does not include the Gateway token.
