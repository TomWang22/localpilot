# Phase 0B.2 reproducible commands

Token values are omitted. The evaluation token remains in `secrets/gateway.token` with mode `0600`.

## Isolated environment

```bash
EVAL_ROOT="/Users/tom/localpilot-upstream/openclaw-eval-0b1"
NODE_BIN="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC="$EVAL_ROOT/runtime/node_modules/openclaw/openclaw.mjs"
TOKEN="$(tr -d '\n' < "$EVAL_ROOT/secrets/gateway.token")"
```

Login-shell Node was left unchanged: bash/fnm default `v22.22.3`. zsh login still reports Homebrew Node `v26.8.1`. Neither default was modified.

## Ollama, loopback only

```bash
OLLAMA_HOST="127.0.0.1:11434" \
OLLAMA_NO_CLOUD="1" \
OLLAMA_NUM_PARALLEL="1" \
OLLAMA_MAX_LOADED_MODELS="1" \
OLLAMA_CONTEXT_LENGTH="2048" \
OLLAMA_KEEP_ALIVE="5m" \
/opt/homebrew/bin/ollama serve
```

Direct baseline request used `POST http://127.0.0.1:11434/api/chat` with `num_ctx=2048`, `num_predict=32`, `temperature=0`. No additional model was downloaded.

## Gateway, foreground, loopback 18791

```bash
env -i \
  PATH="$NODE_BIN:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin" \
  HOME="$EVAL_ROOT/home" \
  USER="tom" \
  LOGNAME="tom" \
  TMPDIR="$EVAL_ROOT/tmp" \
  LANG="en_US.UTF-8" \
  OPENCLAW_HOME="$EVAL_ROOT/home" \
  OPENCLAW_STATE_DIR="$EVAL_ROOT/state" \
  OPENCLAW_CONFIG_PATH="$EVAL_ROOT/config/openclaw.json" \
  OPENCLAW_WORKSPACE_DIR="$EVAL_ROOT/workspace" \
  OPENCLAW_GATEWAY_PORT="18791" \
  OPENCLAW_GATEWAY_TOKEN="$TOKEN" \
  OPENCLAW_DISABLE_BONJOUR="1" \
  OPENCLAW_SKIP_CHANNELS="1" \
  OPENCLAW_NO_AUTO_UPDATE="1" \
  OPENCLAW_OFFLINE="1" \
  OPENCLAW_LOAD_SHELL_ENV="0" \
  CLAWHUB_DISABLE_TELEMETRY="1" \
  DO_NOT_TRACK="1" \
  OLLAMA_HOST="127.0.0.1:11434" \
  "$NODE_BIN/node" "$OC" gateway run --bind loopback --port 18791 --auth token --verbose
```

## OpenClaw agent turn

```bash
env -i \
  PATH="$NODE_BIN:/opt/homebrew/bin:/usr/bin:/bin" \
  HOME="$EVAL_ROOT/home" \
  USER="tom" \
  OPENCLAW_HOME="$EVAL_ROOT/home" \
  OPENCLAW_STATE_DIR="$EVAL_ROOT/state" \
  OPENCLAW_CONFIG_PATH="$EVAL_ROOT/config/openclaw.json" \
  OPENCLAW_WORKSPACE_DIR="$EVAL_ROOT/workspace" \
  OPENCLAW_GATEWAY_PORT="18791" \
  OPENCLAW_GATEWAY_TOKEN="$TOKEN" \
  OPENCLAW_LOAD_SHELL_ENV="0" \
  OLLAMA_HOST="127.0.0.1:11434" \
  "$NODE_BIN/node" "$OC" agent --session-id 0b2-p1c --message "..." --json
```

## Stop

SIGINT the foreground Ollama and Gateway processes. Confirm `11434` and `18791` are free.
