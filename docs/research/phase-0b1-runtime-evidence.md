# Phase 0B.1 runtime evidence

**Status:** isolated published-package bring-up executed on 2026-12-25 America/New_York.  
**Rule:** documentation claims are not runtime results. Tokens are omitted.

## Executive status

The pinned package `openclaw@2026.12.21` was installed into a dedicated prefix and run with fnm Node `v26.15.1`. The Gateway started in the foreground, listened only on loopback port `18791`, required token authentication on protected interfaces, served the Control UI, shut down cleanly, and restarted. No LaunchAgent was created. `~/.openclaw` was not created.

Isolation is path and process isolation under the current macOS user. It is not an operating-system sandbox.

The Gateway did fetch remote catalogs during startup. Those outbound requests are recorded below. No model was configured, no agent message was sent, and Ollama was not started.

## Capability classification

| Capability | Classification | Evidence |
| --- | --- | --- |
| Pinned checkout identity | Runtime verified | Local git: tag `v2026.12.21`, commit `65b513ad40242d1357f02104f3d2a30d1681f6d6` |
| Isolated Node `v26.15.1` | Runtime verified | Dedicated fnm install; login-shell default remained `v22.22.3` |
| Published-package install | Runtime verified | CLI reported `OpenClaw 2026.12.21 (65b513a)` |
| Isolated state/config/workspace | Runtime verified | Writes stayed under the evaluation root |
| Foreground Gateway start | Runtime verified | Ready log and process listing |
| Listening address and port | Runtime verified | `127.0.0.1:18791` and `[::1]:18791` only |
| `/healthz`, `/readyz`, `/startupz` | Runtime verified | Unauthenticated local probes returned HTTP 200 |
| Control UI | Runtime verified | HTML 200; authenticated operator session inspected |
| Missing/wrong token rejection | Runtime verified | `/tools/invoke` HTTP 401; CLI health exit 1 |
| Correct token | Runtime verified | `/tools/invoke` HTTP 200; CLI health exit 0 |
| Clean shutdown | Runtime verified | SIGINT; shutdown completed in 331 ms, then 174 ms after restart |
| Restart | Runtime verified | Second start reached ready and repeated health/auth checks |
| Persistent service absence | Runtime verified | No OpenClaw LaunchAgent or launchctl entry |
| Default-state isolation | Runtime verified | `~/.openclaw` absent after start, stop, and restart |
| Ambient cloud-provider selection | Runtime verified | Session status reported `Model: unknown`; no model configured |
| Outbound catalog isolation | Partially verified | Remote model catalog and ClawHub plugin feed were stored locally |
| Local model chat | Not tested | Out of scope |
| Messaging | Not tested | Forbidden in this phase |
| Browser / computer use | Not tested | Browser plugin disabled; no desktop permission granted |
| Official Docker image for stable `2026.12.21` | Blocked | Docker Hub stable tag absent; GHCR incompletely verified |

## What was installed

| Item | Observed value |
| --- | --- |
| Evaluation root | `/Users/tom/localpilot-upstream/openclaw-eval-0b1` |
| Node | fnm `v26.15.1`, 226M on disk |
| npm used for install | `11.21.3`, executed by the Node 26 binary |
| Package | `openclaw@2026.12.21` |
| Integrity | `sha512-+Yx0FFD8/CSCXBvWAU6N4GCFBD1w7L0tQYNkcWv0u7vsW2CzVFXrcsRVI7HdeLxSYA4rhm/M/apg41J0r+bCjQ==` |
| Lockfile | `runtime/package-lock.json`, lockfileVersion 3, 587 entries, SHA-256 `5f8393ee2b6bae058c62fbe3e6a78427e67f8c7261f3e2645e2528e5ed3858c0` |
| Install result | `added 347 packages in 22s`; wall time 22.25 s |
| Eval disk after runtime | about 963M |
| OpenClaw package tree | 299M |
| npm cache | 297M |

The install used the dedicated Node 26 npm CLI with `--prefix`, a dedicated cache, and a dedicated userconfig. Project `allowScripts` enabled `openclaw@2026.12.21`. The npm debug log records successful completion of:

- `openclaw` preinstall
- `openclaw` postinstall
- `esbuild@0.28.2` postinstall
- `protobufjs@7.6.6` postinstall

npm still printed an `allowScripts` warning for `esbuild` and `protobufjs` after those scripts had exited 0. The install also warned that `node-domexception@1.0.0` is deprecated. No install failure remained. `npm audit` was later run without remediation and reported 24 findings: 14 moderate and 10 high. Those findings were not auto-fixed.

## Gateway runtime

First start: `2026-12-25 20:43:58 EST`. Ready log: `7405.3ms` at `20:44:05.547 EST`. Restart: `20:50:23 EST`, ready `8437.7ms` at `20:50:32.386 EST`.

Observed process environment names were limited to the allowlisted set, including the OpenClaw path overrides, token variable, Bonjour disable, channel skip, auto-update disable, and `OPENCLAW_OFFLINE=1`. Cloud provider keys were absent from that environment.

Effective config, sanitized:

- `gateway.mode=local`
- `gateway.bind=loopback`
- `gateway.port=18791`
- token auth via SecretRef to `OPENCLAW_GATEWAY_TOKEN`
- `tools.profile=minimal`
- exec denied, elevated disabled, filesystem `workspaceOnly`
- browser plugin disabled
- `computer.act` and `screen.snapshot` denied
- empty `channels`

CLI health with the correct token reported plugins loaded, empty channels, `coreReady: true`, and the agent session store under the evaluation state directory.

## Health, authentication, and Control UI

Documented public liveness endpoints `/health`, `/healthz`, `/startup`, `/startupz`, `/ready`, and `/readyz` returned HTTP 200 from local direct requests without a token. Local `/readyz` and `/startupz` included version and readiness details, matching the documented local-direct contract.

Protected checks:

| Check | Result |
| --- | --- |
| `POST /tools/invoke` with no token | HTTP 401 `Unauthorized` |
| `POST /tools/invoke` with a wrong token | HTTP 401 `Unauthorized` |
| `POST /tools/invoke` with the evaluation token | HTTP 200; `session_status` reported model unknown |
| `openclaw health --json` with no token | exit 1; Gateway reachable, credentials required |
| `openclaw health --json` with a wrong token | exit 1; `AUTH_TOKEN_MISMATCH` |
| `openclaw health --json` with the evaluation token | exit 0 |

The Control UI HTML was served on loopback. After token entry, the operator session connected. Details are in `docs/research/phase-0b1-operator-experience.md`.

## Resource measurements

Unrelated applications were left running. Measurements are host observations, not isolated-lab benchmarks.

| Point | Observation |
| --- | --- |
| Inventory baseline, 20:18 | memory free 48%; swap 3087.31 / 4096 MB |
| First start ready log | process RSS about 1009 MB; later post-ready snapshot about 1158 MB |
| Idle after about 5 minutes | main RSS 76–100 MB; two workers about 18–20 MB each; CPU about 0.2–0.4% |
| `/readyz` idle sample | `cpuCoreRatio` 0.008; event loop not degraded |
| Before first SIGINT, 20:50:15 | swap 3794.69 / 4096 MB; memory free 37% |
| After first stop | swap unchanged at that sample; Gateway gone |
| Restart shortly after ready | main RSS about 1061 MB, then 631 MB at 32 s with three workers |
| After final stop, 20:51 | swap 3786.69 / 4096 MB; memory free 43%; eval root 963M |

Swap rose during the experiment while Chrome, Cursor, and other host processes remained active. The Gateway idle RSS later fell well below the startup peak. The host stayed usable. The swap increase is recorded as a host-level observation and is not attributed solely to OpenClaw.

## Isolation findings

Verified:

- Evaluation state, logs, sqlite stores, and workspace paths were used.
- `~/.openclaw`, `~/.config/openclaw`, `~/.clawdbot`, and `~/.openclaw-auth-profile-secrets` remained absent.
- No OpenClaw LaunchAgent was installed.
- Port `18789` stayed free.
- Listener addresses were loopback only.
- Bonjour plugin loaded, but the Gateway process had no UDP sockets.
- Tool policy removed 37 tools under the minimal profile.
- Control UI reported network access as this computer only, commands blocked by default, and tools Minimal.

Limitations and unexpected behavior:

- The Gateway still ran as the current user.
- `OPENCLAW_OFFLINE=1` did not prevent catalog refresh. Source shows that flag currently gates tool-binary download, not the remote model catalog.
- First start logged `remote model catalog applied`. SQLite stored `modelCatalog.remote.v3` from `https://catalog.openclaw.ai/models/v3/catalog.json`, 1,143,956 bytes, `checked_at` 1798249445529.
- SQLite also stored an official plugin catalog snapshot from `https://clawhub.ai/v1/feeds/plugins`, HTTP 200, 293,582 bytes. The snapshot `saved_at` advanced again on restart.
- `update.check` was scheduled even with `OPENCLAW_NO_AUTO_UPDATE=1`. No update was applied. Whether that check made a network request was not confirmed by packet capture.
- Startup loaded 15 plugins, including `bonjour`, `cua-computer`, `anthropic`, and `openai`, even though browser control was disabled and no cloud model was configured.
- Control UI Plugins listed many bundled plugins as Enabled.
- Agents Tools showed machine access `All saved machines` while no machines were saved.
- The first shutdown log included `gmail watcher stopped` even though channel skip was set. Restart logged `gmail-watcher=skipped (hooks-disabled)`.
- Packet capture of every startup socket was not retained. Outbound findings above come from Gateway logs and local state, plus later idle socket listings that showed only loopback listeners.
- A dedicated pre-start resource snapshot immediately before the first Gateway launch was not retained as a separate file. Inventory values from 20:18 are the recorded baseline.

No unexpected write to default OpenClaw state directories was observed. No unrelated application data was opened.

## Shutdown and restart

First SIGINT at `20:50:16 EST` produced `shutdown completed cleanly in 331ms`. Port `18791` closed. Restart reused the same isolated config and token. Health, loopback bind, and auth rejection were repeated. Control UI reconnected on loopback. Final SIGINT at `20:51:01 EST` completed cleanly in 174 ms. The Gateway was left stopped.

## Docker classification

The stable Docker Hub tag `2026.12.21` was not found. Docker Hub returned only `2026.12.21-beta.*` variants. GHCR tag listing remained incompletely verified. Docker evaluation stays deferred. See `docs/research/phase-0b1-evidence/docker-tag-check.md`.

## Failures and remaining blockers

1. PATH/default Node `v22.22.3` still cannot run OpenClaw. The evaluation used a dedicated Node 26 binary instead.
2. Remote catalog fetches occurred despite the offline environment flag.
3. Several bundled plugins loaded even though the evaluation intended a minimal surface.
4. No chat model is configured, so agent messaging remains blocked by design.
5. Host swap remained high. Later local-model tests must account for that contention.
6. GHCR availability of a stable image is still unverified.
7. Startup outbound traffic was not packet-captured.

## What was not done

- No source build
- No Docker pull or Colima start
- No daemon or LaunchAgent
- No Ollama start or model download
- No model configuration
- No agent message
- No messaging account
- No desktop-control permission
- No Phase 0B.2 execution
