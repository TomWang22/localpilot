# Phase 0B.7 reproducible commands

Token values are omitted. The evaluation token remains in `secrets/gateway.token` with mode `0600`.

## Isolated environment

```bash
EVAL_ROOT="/Users/tom/localpilot-upstream/openclaw-eval-0b1"
NODE_BIN="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC="$EVAL_ROOT/runtime/node_modules/openclaw/openclaw.mjs"
```

Dedicated evaluation directories were used. `~/.openclaw` remained absent. `/Applications/OpenClaw.app` remained absent.

## Services

Ollama was restarted against the existing operator model store after an isolated-home start saw no models. No model was downloaded.

```bash
HOME="/Users/tom" OLLAMA_HOST="127.0.0.1:11434" OLLAMA_MODELS="/Users/tom/.ollama/models" \
OLLAMA_NO_CLOUD="1" OLLAMA_NUM_PARALLEL="1" OLLAMA_MAX_LOADED_MODELS="1" \
/opt/homebrew/bin/ollama serve

python3 "$EVAL_ROOT/phase-0b6/webmail/serve_webmail.py"

node "$OC" gateway run --bind loopback --port 18791 --auth token --verbose
```

## Managed-browser infrastructure

```bash
openclaw browser --json profiles
openclaw browser --browser-profile openclaw doctor
openclaw browser --browser-profile openclaw start --headless
openclaw browser --browser-profile openclaw open http://127.0.0.1:8765/inbox?page=1 --label evalmail
openclaw browser --browser-profile openclaw snapshot --efficient --urls
```

Personal `user` and `chrome` profiles were status-checked only. They were not started.

## Agent turn

```bash
openclaw agent --session-id phase-0b7-managed-browser --json --timeout 300 --thinking off \
  --message-file "$EVAL_ROOT/phase-0b7/agent-task.md"
```

The turn failed after a `browser` call used profile `default`.

## Shutdown

Managed Chrome was stopped. Gateway, EvalMail, and Ollama were stopped. The pre-phase config was restored. Ports `11434`, `18791`, `8765`, `18801`, and `18802` were free. Personal Chrome remained running and unattached.
