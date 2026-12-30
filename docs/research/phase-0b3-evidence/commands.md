# Phase 0B.3 reproducible commands

Token values are omitted. The evaluation token remains in `secrets/gateway.token` with mode `0600`.

## Isolated environment

```bash
EVAL_ROOT="/Users/tom/localpilot-upstream/openclaw-eval-0b1"
NODE_BIN="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC="$EVAL_ROOT/runtime/node_modules/openclaw/openclaw.mjs"
TOKEN="$(tr -d '\n' < "$EVAL_ROOT/secrets/gateway.token")"
```

Login-shell Node was left unchanged: bash/fnm default `v22.22.3`. zsh login still reports Homebrew Node `v26.8.1`.

## Ollama, loopback only

```bash
OLLAMA_HOST="127.0.0.1:11434" \
OLLAMA_NO_CLOUD="1" \
OLLAMA_NUM_PARALLEL="1" \
OLLAMA_MAX_LOADED_MODELS="1" \
OLLAMA_KEEP_ALIVE="5m" \
/opt/homebrew/bin/ollama serve
```

No additional model was downloaded. `llama3.1:8b` was present and was not loaded.

## Direct comparison harness

```bash
cd "$EVAL_ROOT/logs/phase-0b3"
python3 run_direct.py llama3.2:1b A
python3 run_direct.py llama3.2:1b B
python3 run_direct.py llama3.2:1b C
python3 run_direct.py llama3.2:3b A
python3 run_direct.py llama3.2:3b B
python3 run_direct.py llama3.2:3b C
python3 run_tools_direct.py llama3.2:1b
python3 run_tools_direct.py llama3.2:3b
```

Condition C required the captured OpenClaw system prompt and the source-reconstructed Tool Search schemas. The first 1B C run omitted tools because the reconstructed tools file was written after that run started. A later verification reran 1B C with those tools present and wrote `direct-llama3.2-1b-C-tools-suite.json`.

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

## OpenClaw comparison harness

```bash
cd "$EVAL_ROOT/logs/phase-0b3"
python3 run_openclaw.py llama3.2-1b D
python3 run_openclaw.py llama3.2-1b E
python3 run_openclaw.py llama3.2-1b E0
python3 run_openclaw.py llama3.2-3b D
python3 run_openclaw.py llama3.2-3b E
python3 run_openclaw.py llama3.2-3b E0
python3 run_tools_openclaw.py llama3.2-1b
python3 run_tools_openclaw.py llama3.2-3b
```

Condition D used `tools.profile: minimal` with Tool Search left at the default. Condition E set `tools.toolSearch: false`. Condition E0 also denied `presence`, `gateway`, and `session_status`. RT-09 exposed only `read`.

## Shutdown

Gateway and Ollama were stopped with `SIGINT`. Ports `18791` and `11434` were confirmed free. The 0B.2 evaluation config was restored after the experiments.

The later 1B C-tools verification started loopback Ollama only, did not start the Gateway, and stopped Ollama again. Ports were confirmed free.
