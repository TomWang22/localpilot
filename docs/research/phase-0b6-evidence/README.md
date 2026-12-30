# Phase 0B.6 evidence

Sanitized configs, screenshot fixtures, checker scores, replies, host samples, and webmail smoke results for Phase 0B.6. Gateway tokens, cloud credentials, and personal mailbox content are omitted.

Live evaluation files remain under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b6/`. The copies here are the product-tree record.

| Path | Contents |
| --- | --- |
| `commands.md` | Reproducible isolated commands |
| `configs/openclaw.vision.json` | Vision-gate config. Token is a SecretRef |
| `configs/openclaw.pre-0b6.json` | Restored pre-phase evaluation config |
| `prompts/vision-task.txt` | Screenshot JSON task. No ground truth |
| `ground-truth/screenshots.json` | Checker-only screenshot truth |
| `fixtures/png/` | Disposable 1280×800 screenshots |
| `logs/direct-summary.json` | First direct pass, `num_predict` 1024 |
| `logs/direct-4096-summary.json` | Corrective direct pass, `num_predict` 4096 |
| `logs/openclaw-model-run-confirmation/` | OpenClaw image-input reply and score |
| `logs/openclaw-image-describe-confirmation/` | OpenClaw image description |
| `logs/openclaw-agent-gate/` | Agent tool-list inspection |
| `logs/openclaw-nodes/` | Empty node status and list |
| `logs/webmail-smoke.json` | Disposable EvalMail HTTP checks |
| `logs/abort-samples.jsonl` | Host samples during vision runs |
| `logs/shutdown-verify.txt` | Gateway and Ollama stop, restored config, ports released |
| `logs/shutdown-recheck.txt` | Later port and isolation recheck |
| `webmail/serve_webmail.py` | Loopback EvalMail server. No ground truth |

The personal Yahoo mailbox was not accessed. The native macOS app was not installed.
