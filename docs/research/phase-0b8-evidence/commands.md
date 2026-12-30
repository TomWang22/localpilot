# Phase 0B.8 reproducible commands

Token values are omitted. The evaluation token remains in `secrets/gateway.token` with mode `0600`. Synthetic EvalMail credentials were used only inside the evaluation tree and are omitted here.

## Isolated environment

```bash
EVAL_ROOT="/Users/tom/localpilot-upstream/openclaw-eval-0b1"
NODE_BIN="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC="$EVAL_ROOT/runtime/node_modules/openclaw/openclaw.mjs"
```

Dedicated evaluation directories were used. `~/.openclaw` remained absent. `/Applications/OpenClaw.app` remained absent.

## Services

```bash
python3 "$EVAL_ROOT/phase-0b8/webmail/serve_webmail.py"

# Disposable Chrome started before OpenClaw, with a dedicated user-data-dir.
# Inspect remote debugging was enabled only on that disposable profile.

node "$OC" gateway run --bind loopback --port 18791 --auth token --verbose
```

Ollama was not started. No model was loaded.

## Existing-session attach

```bash
openclaw browser --json profiles
openclaw browser --browser-profile eval-disposable status
openclaw browser --browser-profile user status
openclaw browser --browser-profile eval-disposable start
openclaw browser --browser-profile eval-disposable tabs
openclaw browser --browser-profile eval-disposable snapshot --target-id <tab> --format ai
openclaw browser --browser-profile eval-disposable stop
```

The built-in `user` profile was status-checked only. It was not started.

The first auto-connect failed because `DevToolsActivePort` was absent after a `--remote-debugging-port` launch. The later inspect-page attach succeeded against disposable Chrome pid `73559`.

## Shutdown

Existing-session attach was stopped. Disposable Chrome, EvalMail, and the Gateway were stopped. The pre-phase config was restored. Personal Chrome remained running and unattached.
