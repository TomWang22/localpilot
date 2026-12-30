# Phase 0B.1 installation runbook

**Status:** executed on 2026-12-25 America/New_York.  
**Approval:** installation and Gateway runtime verification were authorized after the inventory proposal.

## Decision

The first macOS runtime test used the pinned published package `openclaw@2026.12.21`, installed into a dedicated prefix and launched with a dedicated fnm Node `v26.15.1`.

## Path comparison after execution

| Path | Result |
| --- | --- |
| Published package | Installed and started successfully |
| Source checkout | Still unused for runtime; no `node_modules` or `dist` required for this test |
| Official Docker image | Deferred. Docker Hub has no stable `2026.12.21` tag. GHCR remains incompletely verified |

## Runtime used

1. fnm default remained `v22.22.3`.
2. Node `v26.15.1` was installed with fnm.
3. npm was executed through that dedicated Node environment. The successful install log records Node `v26.15.1` and npm `11.21.3`.
4. Homebrew Node `v26.8.1` was not used.

Login-shell verification after the experiment still reported default Node `v22.22.3`.

## Lifecycle scripts

Observed during the successful install:

- `openclaw` preinstall completed
- `openclaw` postinstall completed
- `esbuild` and `protobufjs` postinstall scripts also completed with code 0
- npm still warned that those two packages were not covered by `allowScripts`

Project config allowed `openclaw@2026.12.21`. The CLI flag `--allow-scripts` was not used for the successful project-scoped install.

The following were not run:

- official installer script
- `npx openclaw@latest`
- `openclaw onboard --install-daemon`
- `openclaw gateway install`
- global npm install
- source build
- Docker Compose
- Colima start

## Isolated layout used

```text
EVAL_ROOT=/Users/tom/localpilot-upstream/openclaw-eval-0b1
OPENCLAW_HOME=$EVAL_ROOT/home
OPENCLAW_STATE_DIR=$EVAL_ROOT/state
OPENCLAW_CONFIG_PATH=$EVAL_ROOT/config/openclaw.json
OPENCLAW_WORKSPACE_DIR=$EVAL_ROOT/workspace
OPENCLAW_GATEWAY_PORT=18791
```

The token was stored in `$EVAL_ROOT/secrets/gateway.token` with mode `0600` and was not committed.

## Configuration used

The evaluation config set local mode, loopback bind, port 18791, token SecretRef auth, minimal tools, denied exec, disabled elevation, workspace-only filesystem, disabled browser plugin, denied computer/screen node commands, and empty channels.

Process environment also set Bonjour disable, channel skip, auto-update disable, and `OPENCLAW_OFFLINE=1`. Cloud provider keys were not passed through.

Observed limitation: those flags did not prevent remote model-catalog or ClawHub plugin-feed fetches. `models.catalogRefresh.enabled` was not set to false in the executed config.

## Isolation boundaries and limitations

Achieved:

- Dedicated Node binary
- Dedicated package prefix
- Dedicated OpenClaw home, state, config, and workspace
- Loopback bind on a non-default port
- Explicit token auth
- No daemon
- No messaging accounts
- No cloud inference configuration
- Exec denied
- No desktop-control permission grant

Limitations:

- The Gateway ran as the current macOS user.
- Directory isolation is not an operating-system sandbox.
- Any local process can attempt loopback connections.
- Several bundled plugins still loaded.
- Remote catalog fetches occurred.

## Commands that were executed

Sanitized command records are in `docs/research/phase-0b1-evidence/install-and-runtime.md`.

Gateway start used:

```bash
openclaw gateway run --bind loopback --port 18791 --auth token --verbose
```

Stop used SIGINT. No LaunchAgent was created.

## Model dependency

The Gateway started and passed health/auth checks without a configured model. Chat remained unavailable. Existing Ollama models were inspected on disk only. See `docs/research/phase-0b2-proposal.md`.

## Recovery notes from the executed run

- `~/.openclaw` was not created.
- Default Node was not changed.
- Lifecycle scripts completed; warnings were recorded and not auto-remediated.
- No interactive onboarding was required because an explicit local config was supplied.
- Remote catalog refresh should be disabled in any later isolated run.
