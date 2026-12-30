# Phase 0B.6 reproducible commands

Token values are omitted. The evaluation token remains in `secrets/gateway.token` with mode `0600`.

## Isolated environment

```bash
EVAL_ROOT="/Users/tom/localpilot-upstream/openclaw-eval-0b1"
NODE_BIN="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC="$EVAL_ROOT/runtime/node_modules/openclaw/openclaw.mjs"
```

Dedicated evaluation directories were used. `~/.openclaw` remained absent. `/Applications/OpenClaw.app` remained absent.

## Authorized model pull

Identity, license, and size were inspected before download. The pull used the already running loopback Ollama.

```bash
ollama pull qwen3-vl:2b
ollama show qwen3-vl:2b
```

No other model was downloaded. `llama3.1:8b` stayed unloaded.

## Direct vision

```bash
python3 "$EVAL_ROOT/phase-0b6/run_vision.py"
python3 "$EVAL_ROOT/phase-0b6/run_vision_4096.py"
```

## OpenClaw vision gate

```bash
openclaw infer model run --gateway --json --file confirmation.png --thinking off
openclaw infer image describe --json --file confirmation.png
openclaw nodes status --json
openclaw agent --session-id phase-0b6-vision-gate --json --message '...'
```

## Disposable webmail smoke

```bash
python3 "$EVAL_ROOT/phase-0b6/webmail/serve_webmail.py"
curl -sS http://127.0.0.1:8765/inbox?page=1
```

The server was stopped after the smoke checks. No agent browsed EvalMail.
