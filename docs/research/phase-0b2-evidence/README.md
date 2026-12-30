# Phase 0B.2 evidence

Sanitized command records, actual prompt outputs, and host measurements for Phase 0B.2. Gateway tokens, cloud credentials, and personal data are omitted.

Live evaluation files remain under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/logs/phase-0b2/`. The copies in `logs/` are the product-tree record.

| File | Contents |
| --- | --- |
| `commands.md` | Reproducible isolated commands |
| `openclaw.json.sanitized` | Evaluation config after local-model setup; token is a SecretRef |
| `logs/pre-inference-hardening.md` | Supported disable options identified before inference |
| `logs/npm-audit.txt` | 24 npm audit findings; no upgrade applied |
| `logs/ollama-identity.txt` | Loopback listen, installed models, `llama3.2:1b` metadata |
| `logs/ollama-baseline-cold.json` / `logs/ollama-baseline-warm.json` | Direct Ollama baseline |
| `logs/ollama-prompt-suite.json` | Direct Ollama prompt suite |
| `logs/openclaw-0b2-p*.json` | OpenClaw prompt attempts at 2048, 4096, and 8192 |
| `logs/operator-*.txt` | Control UI chat, session inspection, separate conversation, persistence |
| `logs/failure-*.json` / `.txt` | Ollama-unavailable failure |
| `logs/network-scoped-idle.txt` | PID-scoped socket listing |
| `logs/network-idle-pre.txt` | Broader socket listing; unrelated PIDs must not be attributed to OpenClaw |
| `logs/catalog-timestamps-pre-restart.txt` | ClawHub snapshot during 0B.2 |
| `logs/clawhub-0b1-after-restart.txt` | Phase 0B.1 ClawHub snapshot timestamp |
| `logs/gateway-*-excerpts.txt` | Sanitized Gateway and Ollama runtime excerpts |
| `logs/gateway-shutdown-excerpts.txt` | 0B.2 Gateway shutdown durations |
| `logs/shutdown-verify.txt` / `logs/shutdown-recheck.txt` | Ports released after shutdown |

Execution window: 2026-12-25 21:10–21:19 America/New_York. Shutdown recheck: 21:22:44 EST.
