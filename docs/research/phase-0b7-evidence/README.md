# Phase 0B.7 evidence

Sanitized configs, EvalMail snapshots, one message screenshot, managed-browser logs, the failed agent turn, and shutdown verification. Gateway tokens, personal Chrome process details, cookies, and Yahoo Mail content are omitted.

Live evaluation files remain under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b7/`. The copies here are the product-tree record.

| Path | Contents |
| --- | --- |
| `commands.md` | Reproducible isolated commands |
| `configs/openclaw.managed-browser.json` | Track A browser-enabled config. Token is a SecretRef |
| `configs/openclaw.pre-0b7.json` | Restored pre-phase evaluation config |
| `agent-task.md` | Bounded inbox-listing task. No ground truth |
| `browser/` | EvalMail snapshots and one message screenshot |
| `logs/browser-*.log` | Doctor, start, search, message, navigation, and scope checks |
| `logs/agent-managed-browser.json` | Failed `llama3.2:3b` browser-agent turn |
| `logs/managed-chrome-pid.txt` | Isolated managed Chrome command line |
| `logs/pre-agent-host.log` | Host sample and evaluate-disabled check |
| `logs/shutdown.txt` | Service stop, restored config, and port release |

The personal Yahoo mailbox was not accessed. Personal Chrome was not attached.
