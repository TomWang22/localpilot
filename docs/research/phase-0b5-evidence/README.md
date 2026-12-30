# Phase 0B.5 evidence

Sanitized fixtures, prompts, configs, replies, checker scores, and host samples for Phase 0B.5. Gateway tokens, cloud credentials, and personal data are omitted.

Live evaluation files remain under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b5/`. The copies here are the product-tree record.

| Path | Contents |
| --- | --- |
| `commands.md` | Reproducible isolated commands |
| `harness/` | Fixture builder, comparative harness, independent checker |
| `prompts/task-rules.txt` | Shared RW-01A task rules. No ground truth |
| `configs/openclaw.A1.json` | A1 config. Token is a SecretRef |
| `configs/openclaw.A2.json` | A2 config. Token is a SecretRef |
| `fixtures/rw01a-10/` | Executed 10-message set |
| `fixtures/rw01a-30/` | Prepared 30-message set. Not executed |
| `fixtures/rw01a-100/` | Prepared 100-message set. Not executed |
| `ground-truth/` | Checker-only tables. Not given to the agent |
| `logs/A0-rw01a-10/` | Direct Ollama prompt, reply, and score |
| `logs/A1-rw01a-10/` | OpenClaw supplied-text prompt, reply, primary score, and supplementary content review |
| `logs/A2-rw01a-10/` | OpenClaw workspace-read prompt, reply, score, and tool trace |
| `logs/abort-criteria.txt` | Reused Phase 0B.3 resource abort criteria |
| `logs/abort-samples.jsonl` | Host samples taken before A0, A1, and A2 |
| `logs/gateway-A1.log.excerpts.txt` | A1 listen, tool-policy, and scheduler lines |
| `logs/gateway-A2.log.excerpts.txt` | A2 listen, tool-policy, and scheduler lines |
| `logs/ollama-serve-excerpts.txt` | Loopback listen and Metal lines |
| `logs/shutdown-verify.txt` | Gateway and Ollama stop, restored config, ports released |
| `logs/shutdown-recheck.txt` | Later port and isolation recheck |
| `inspection/cua-driver-recording-docs.txt` | Installed CUA Driver 0.37.0 recording-doc excerpts. Runtime recording not executed |
| `inspection/macos-companion-source-notes.txt` | Pinned macOS companion source and docs inspection. App not installed |

Execution window: 2026-12-26 09:36–09:39 America/New_York. Larger 30-message and 100-message conditions were prepared and not run.

The original A2 harness print omitted `verdict` because the checker returned before setting it on parse failure. The checker was corrected after the run. The A2 reply was re-scored without a new model call. The recorded A2 verdict is `fail`.

Full OpenClaw CLI JSON payloads remain in the evaluation root. Those payloads include evaluation workspace paths. They do not include the Gateway token.
