# Phase 0B.5 reproducible commands

Token values are omitted. The evaluation token remains in `secrets/gateway.token` with mode `0600`.

## Isolated environment

```bash
EVAL_ROOT="/Users/tom/localpilot-upstream/openclaw-eval-0b1"
NODE_BIN="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC="$EVAL_ROOT/runtime/node_modules/openclaw/openclaw.mjs"
TOKEN="$(tr -d '\n' < "$EVAL_ROOT/secrets/gateway.token")"
```

Dedicated evaluation directories were used. `~/.openclaw` remained absent. `/Applications/OpenClaw.app` remained absent.

## Ollama, loopback only

```bash
OLLAMA_HOST="127.0.0.1:11434" \
OLLAMA_NO_CLOUD="1" \
OLLAMA_NUM_PARALLEL="1" \
OLLAMA_MAX_LOADED_MODELS="1" \
OLLAMA_KEEP_ALIVE="5m" \
/opt/homebrew/bin/ollama serve
```

No additional model was downloaded. `llama3.1:8b` stayed unloaded. The loaded evaluation model was `llama3.2:3b`, digest `a80c4f17acd55265feec403c7aef86be0c25983ab279d83f3bcd3abbcb5b8b72`, Q4_K_M.

## Fixture and checker preparation

```bash
python3 "$EVAL_ROOT/phase-0b5/build_corpus.py"
python3 "$EVAL_ROOT/phase-0b5/check_report.py" \
  "$EVAL_ROOT/phase-0b5/logs/A0-rw01a-10/reply.txt" \
  "$EVAL_ROOT/phase-0b5/ground-truth/rw01a-10.json"
```

Ground truth stayed outside the agent workspace.

## Comparative runs

```bash
python3 "$EVAL_ROOT/phase-0b5/run_rw01a.py" A0 rw01a-10
python3 "$EVAL_ROOT/phase-0b5/run_rw01a.py" A1 rw01a-10
python3 "$EVAL_ROOT/phase-0b5/run_rw01a.py" A2 rw01a-10
```

A1 used `configs/openclaw.A1.json`. A2 used `configs/openclaw.A2.json`. Both Gateways bound loopback port `18791` with token auth and ran in the foreground.

A2 copied the 10 fixtures into `workspace/rw01a/` with mode `0444` before the run.

## Conditions not executed

```text
A0/A1/A2 rw01a-30
A0/A1/A2 rw01a-100
```

Those sets remain prepared. They were not run because the 10-message conditions did not produce a reliable report, and A2 already recorded context overflow on 10 short files.

## Installed CUA recording-document inspection

No recording was started. The installed dylib was inspected with `strings`.

```bash
strings "/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/@trycua/cua-driver-darwin-arm64/libcua_driver_sdk.dylib" \
  | rg "RECORDING.md# Recording and replay|turn-NNNNN|replay_trajectory"
```

The extracted documentation excerpt is `inspection/cua-driver-recording-docs.txt`. Runtime recording remains unexecuted.

## Shutdown

Stop the foreground Gateway and the evaluation Ollama process. Confirm ports `11434` and `18791` are free. Restore the pre-0B.5 evaluation config. Do not install a LaunchAgent.
