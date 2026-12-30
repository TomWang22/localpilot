# OpenClaw source audit

**Phase:** 0A  
**Investigation target:** OpenClaw `v2026.12.21`  
**Evidence class:** source inspection and official documentation. No OpenClaw runtime was started. No installation script was executed.

## Acquisition record

| Field | Value |
| --- | --- |
| Official repository | https://github.com/openclaw/openclaw |
| Official documentation | https://docs.openclaw.ai/ |
| Local clone | `/Users/tom/localpilot-upstream/openclaw` (sibling of this product tree) |
| Acquisition date | Clone checkout completed 2026-12-25 20:02 America/New_York (2026-12-26 01:02 UTC), from the clone directory timestamp |
| Clone method | `git clone --filter=blob:none --branch v2026.12.21 --single-branch` |
| Selected release | `v2026.12.21` (latest non-prerelease GitHub release at acquisition) |
| Annotated tag object | `1b4506cbe55cf8e6329be9a5d086d0bfa76105f7`. The tag contains a PGP signature. Local signature verification was not performed because `gpg` is not installed on the investigation host. |
| Commit SHA | `65b513ad40242d1357f02104f3d2a30d1681f6d6` |
| Commit subject | `docs(release): refresh 12.21 audit after FRV 6 repairs` |
| Commit timestamp | 2026-12-25 07:14:20 +0000 |
| License | MIT (`LICENSE`, `package.json` `"license": "MIT"`) |
| Copyright | OpenClaw Foundation, 2026 |
| Package version | `package.json` version `2026.12.21` |
| npm package | `openclaw@2026.12.21` |
| npm integrity | `sha512-+Yx0FFD8/CSCXBvWAU6N4GCFBD1w7L0tQYNkcWv0u7vsW2CzVFXrcsRVI7HdeLxSYA4rhm/M/apg41J0r+bCjQ==` |
| Node engines | `>=24.16.0 <25 \|\| >=26.1.0` |
| Package manager | `pnpm@12.15.0` |
| Lockfile | `pnpm-lock.yaml` present (`lockfileVersion: '9.0'`). Root `.gitignore` lists `pnpm-lock.yaml` |
| Nested package engines | `packages/gateway-protocol/package.json` declares Node `>=22.19.0`, which differs from the root engines field |
| Lifecycle scripts | `preinstall`: `scripts/preinstall-package-manager-warning.mjs`; `postinstall`: `scripts/postinstall-bundled-plugins.mjs` |
| Checkout state | Detached HEAD at the release commit |
| Working tree size after checkout | about 1.6 GiB |
| `node_modules` | Not installed |
| Install scripts | Inspected, not executed |

A newer prerelease, `v2026.12.24-beta.1`, existed at acquisition and was not selected.

The investigation host reported Node `v22.22.3`. That does not satisfy the inspected `engines` field. This is an environment observation, not a runtime test of OpenClaw.

## Why this release

`v2026.12.21` was the newest GitHub release marked `prerelease: false` when the clone was taken. The GitHub release notes name the same commit SHA. Official docs at acquisition also identified `v2026.12.21` as the current release.

## Repository shape

Inspected top-level areas include:

- `src/` — Gateway, agents, pairing, memory, plugins, cron, daemon, TLS, node host
- `extensions/` — channel, provider, browser, computer-use, memory, and skill plugins
- `apps/` — macOS, iOS, Android, and related native apps
- `docs/` — in-tree documentation
- `scripts/install.sh`, `scripts/install.ps1` — installer sources
- `Dockerfile`, `docker-compose.yml`, `docker-entrypoint.mjs`
- `packages/` — protocol and client packages

`src/` contained about 31,990 files at inspection. This audit is a capability trace, not a complete line-by-line review.

## Installer and service inspection

`scripts/install.sh` is a long installer. The inspected header sets `set -euo pipefail`, sources `scripts/install-policy.sh`, and can re-exec under `/bin/bash` on macOS. Official docs state that the public installer can install Node, install OpenClaw, start onboarding, and offer a background Gateway service.

Daemon installation exists in source under `src/daemon/`, including systemd and related service modules, and `src/cli/daemon-cli/`. Official docs state that `openclaw gateway install` creates a LaunchAgent on macOS, a systemd user service on Linux/WSL2, or a Scheduled Task on Windows.

These paths were not executed. No persistent service was installed.

## Dependency requirements

From inspected `package.json` and npm metadata for `openclaw@2026.12.21`:

- Node 24.16.0+ on the 24.x line, or Node 26.1.0+
- Official docs additionally recommend Node 24.24.0+ or 26.15.1+ for security, and a WAL-reset-safe linked SQLite library
- Building from source requires `pnpm`
- Git installs are documented as needing more than 4 GB of memory
- Production dependency count on the published npm package: 76
- Notable published dependencies include `grammy`, `playwright-core`, `@modelcontextprotocol/sdk`, `openai`, `@anthropic-ai/sdk`, `@trycua/cua-driver`, `kysely`, `express`, `ws`

Channel plugins such as WhatsApp declare additional dependencies, for example `baileys` `7.0.0-rc14` in `extensions/whatsapp/package.json`.

## Capability traces

Each subsection records source evidence, documented behavior, limitations, and LocalPilot relevance. Runtime verification was not performed.

### Gateway architecture

**Source inspection**

- Entry: `src/gateway/server.ts` exports `startGatewayServer(port = 18789, ...)`. `DEFAULT_GATEWAY_PORT = 18789` is also defined in `src/config/paths.ts`.
- HTTP server: `src/gateway/server-http.ts` `createGatewayHttpServer` uses Node `http.createServer` or `https.createServer`.
- Bind resolution: `src/gateway/server-runtime-config.ts` and `src/gateway/net.ts`.
- Start guard: `src/cli/gateway-cli/pre-bootstrap.ts` refuses start unless `gateway.mode=local`, except documented unconfigured/dev overrides.
- Default bind mode: `defaultGatewayBindMode()` returns `"loopback"` on ordinary hosts and `"auto"` in containers (`src/gateway/net.ts`). Loopback resolves to `127.0.0.1`. Loopback can also listen on `::1` when bindable. Container `auto` and `lan` resolve to `0.0.0.0`.
- Profile ports: `dev` uses `19001`; other named profiles hash into `20000 + hash % 40000` (`src/cli/profile-utils.ts`).
- WebSocket transport: `src/gateway/server/ws-transport.ts` and `src/gateway/server/ws-connection.ts`.
- Protocol package: `packages/gateway-protocol/`. `PROTOCOL_VERSION = 4`. Pre-auth payload cap is 64 KiB; post-auth cap is 25 MiB.
- Health routes: `src/gateway/gateway-http-route-contracts.ts` maps `/health`, `/healthz`, `/ready`, `/readyz`, `/startup`, and `/startupz`. Liveness can return without auth. Ready/startup details are limited to direct-local or authenticated callers (`src/gateway/server-http-probes.ts`).

**Documented behavior**

Official architecture docs describe one long-running Gateway per host, WebSocket clients, nodes with `role: node`, and a default listen address of `127.0.0.1:18789`.

**Limitations**

Default host bind is loopback. LAN or tailnet exposure is an explicit configuration change and requires auth (`src/gateway/server-runtime-config.ts` rejects non-loopback bind with `gateway.auth.mode=none`).

**LocalPilot relevance**

A single local control plane for sessions, channels, and tools is relevant. LocalPilot still needs a private-network product architecture that does not depend on a hardcoded address or a localhost-only design.

### Agent execution lifecycle

**Source inspection**

- Embedded runner entry: `src/agents/embedded-agent-runner/run.ts` re-exports `runEmbeddedAgent` from `run-orchestrator.ts`.
- Orchestrator: `src/agents/embedded-agent-runner/run-orchestrator.ts` `runEmbeddedAgent` coordinates lifecycle, transcripts, hooks, exec grants, and plugin runtime generation.
- Gateway turn path: `src/gateway/agent-turn/` dispatches into `agentCommandFromGatewayIngress`.
- Channel reply path: `src/auto-reply/reply/agent-runner-execution.ts` and fallback candidates eventually call the embedded runner.
- Attempt execution lives under `src/agents/embedded-agent-runner/run/`. The built-in loop is `packages/agent-core/src/agent-loop.ts`.
- Harness: `src/agents/harness/`. Other runtimes such as CLI backends are separate harnesses.
- Abort helpers: `src/agents/embedded-agent-runner/runs.ts`.
- Default session store path: `resolveOpenClawAgentSqlitePath` in `src/state/openclaw-agent-db.paths.ts` resolves `<stateDir>/agents/<agentId>/agent/openclaw-agent.sqlite`. Docs describe `sessions.json` as a legacy migration source.

**Documented behavior**

Gateway docs describe `agent` RPC acceptance, streaming `agent` events, and a final result with `runId`.

**Limitations**

Lifecycle behavior was not executed. Fallback, compaction, and recovery paths exist in source and tests, but Phase 0A did not run them.

**LocalPilot relevance**

A durable turn lifecycle with transcripts, abort, and recovery is required. Reuse versus independent implementation remains open.

### Model provider abstraction

**Source inspection**

- Transport registry: `packages/ai/src/providers/register-builtins.ts` registers APIs such as `openai-completions`, `anthropic-messages`, and Google APIs. This registry is keyed by `model.api`, not vendor id.
- Stream entry: `src/llm/stream.ts`.
- `src/llm/model-registry.ts` is a TypeScript interface, not a populated catalog.
- `src/provider-runtime/` currently contains retry helpers (`operation-retry.ts`), not the provider implementations.
- Provider plugins under `extensions/` register through `api.registerProvider`, including `anthropic`, `openai`, `ollama`, `lmstudio`, `llama-cpp`, `vllm`, `sglang`, and `omlx`.
- Ollama plugin entry: `extensions/ollama/index.ts` registers a provider through the plugin SDK. Ollama inference lives in the extension, not in `src/`.

**Documented behavior**

Official model docs use `provider/model` refs, primary/fallback selection, and a large provider directory. Local examples include `ollama/...`, `lmstudio/...`, and `vllm/*`.

**Limitations**

Provider plugins were not loaded. Catalog refresh from `openclaw/catalog` is documented as a network fetch; that fetch was not performed.

**LocalPilot relevance**

A provider abstraction is reusable in principle. LocalPilot must keep inference local by default and not require an external provider.

### Local foundation model integration

**Source inspection**

Local or self-hosted provider plugins exist:

| Plugin | Manifest evidence |
| --- | --- |
| Ollama | `extensions/ollama/openclaw.plugin.json` / `index.ts` |
| LM Studio | `extensions/lmstudio/openclaw.plugin.json` (`providers: ["lmstudio"]`) |
| llama.cpp | `extensions/llama-cpp/openclaw.plugin.json` (GGUF chat, embeddings, local images) |
| vLLM | `extensions/vllm/openclaw.plugin.json` |
| SGLang | `extensions/sglang/`; default base URL `http://127.0.0.1:30000/v1` in `extensions/sglang/defaults.ts` |
| oMLX | `extensions/omlx/openclaw.plugin.json` provider `omlx`. No `extensions/mlx` directory was found |
| Apple Foundation Models | `extensions/apple-fm/` present |

ONNX is not a local chat provider. `extensions/onnx/openclaw.plugin.json` registers `decisionProviders: ["onnx"]`, is disabled by default, and describes local typed decisions.

**Documented behavior**

Ollama docs require the native API base URL without `/v1`, because the OpenAI-compatible path is documented as breaking tool calling. vLLM and oMLX docs use default URLs on `127.0.0.1`. Those defaults are configurable examples, but they are localhost defaults rather than a private-network discovery design.

**Limitations**

No local model was downloaded or queried. LAN inference endpoints were not contacted.

**LocalPilot relevance**

OpenClaw already treats local runtimes as first-class providers. Suitability for screenshot understanding and GUI control remains unverified.

### Tool calling

**Source inspection**

- Tool assembly: `src/agents/agent-tools.ts` and related assembly files.
- Loop dispatch: `packages/agent-core/src/agent-loop.ts` executes assistant `toolCall` blocks.
- Plugin tools: `src/plugins/registry-registrars.ts` refuses tool registration unless the manifest declares `contracts.tools`.
- MCP: session MCP tools are materialized under `src/agents/agent-bundle-mcp-*.ts`. OpenClaw can also serve tools over MCP from `src/mcp/`.
- Computer tool: `src/agents/tools/computer-tool.ts`.

**Documented behavior**

Tools are policy-gated. The `coding` profile excludes `computer` unless explicitly allowed.

**Limitations**

No tool call was executed.

**LocalPilot relevance**

Structured tool calling is necessary. Policy must remain outside the model.

### Memory and persistent knowledge

**Source inspection**

- Canonical root memory filename: `MEMORY.md` in `src/memory/root-memory-files.ts`. `src/memory/` is filename and artifact-path helpers, not the search engine.
- Memory engine: `extensions/memory-core/`, including `memory_search` / `memory_get` in `extensions/memory-core/src/memory-tool-contract.ts` and search manager code under `extensions/memory-core/src/memory/`.
- Optional plugins: `extensions/memory-wiki/`, `extensions/memory-lancedb/`, `extensions/knowledge/`, `extensions/active-memory/`.

**Documented behavior**

Memory docs describe `USER.md`, `MEMORY.md`, daily notes, `memory_search` / `memory_get`, and state that memory does not enforce policy.

**Limitations**

No workspace memory was created or searched at runtime.

**LocalPilot relevance**

File-backed local knowledge plus search is relevant. Approved corrections and procedure memory for LocalPilot may need a stricter workflow store than chat memory.

### Skills and workflow instructions

**Source inspection**

- Skill loader: `src/skills/loading/local-loader.ts` loads `SKILL.md` from a skill directory.
- Attempt preparation: `src/agents/embedded-agent-runner/skill-runtime.ts`.
- Skill Workshop plugin: `extensions/skill-workshop/openclaw.plugin.json` describes “Learned skills each agent saves from its own work.”

**Documented behavior**

Skills are markdown instruction directories loaded by precedence. Skill Workshop can save and update skills with undo. This is instruction memory, not model fine-tuning.

**Limitations**

No skill was loaded into a running agent. Demonstration-to-procedure extraction for GUI workflows was not verified.

**LocalPilot relevance**

Skill files are a candidate representation for taught procedures. They are not evidence that OpenClaw already learns validated GUI procedures from demonstrations.

### Plugin architecture

**Source inspection**

- Loader: `src/plugins/loader.ts` and `src/plugins/loader-runtime-load.ts`.
- Manifest filename constant: `PLUGIN_MANIFEST_FILENAME = "openclaw.plugin.json"` in `src/plugins/manifest.ts`.
- SDK: `src/plugin-sdk/`, including `definePluginEntry`.
- Trust reasons are enumerated in `src/plugins/plugin-trust.ts`, including `bundled`, `trusted-official`, and third-party origins.

**Documented behavior**

Plugins can add channels, providers, tools, skills, and services. Plugins run in the Gateway process. Docs warn that third-party plugins are untrusted code.

**Limitations**

No plugin was installed or activated.

**LocalPilot relevance**

A plugin boundary is useful. LocalPilot needs a stronger isolation and approval model for specialized plugins that can affect the desktop.

### Browser and native computer interaction

**Source inspection**

- Browser plugin: `extensions/browser/openclaw.plugin.json` is enabled by default. Engines registered in `extensions/browser/src/browser/engines/registry.ts` are `chromium`, `lightpanda`, and `kitesurf`. Managed Chrome is launched, then Playwright attaches over CDP (`pw-session-cdp-transport.ts`). Existing-session attach uses Chrome MCP.
- Browser tool facts mark `browser` with `profiles: []` (`src/agents/core-tool-facts.ts`), so a restrictive profile does not include it unless allowed.
- Browser SSRF policy lives in `src/infra/net/ssrf.ts`. Browser config forces `allowPrivateNetwork: false`; private access requires `dangerouslyAllowPrivateNetwork` (`extensions/browser/src/browser/config.ts`). Docs state Playwright routing is not a complete network firewall.
- Computer tool: `src/agents/tools/computer-tool.ts`. It is omitted when `modelHasVision === false` or no computer transport is available (`src/agents/openclaw-tools.ts`). Screenshots are captured on demand or after an action (`AFTER_ACTION_SCREENSHOT_DELAY_MS = 500`, reference width 1280).
- Node commands: `screen.snapshot` and `computer.act`. `computer.act` requires `executionId` (`src/plugins/computer-use-registration.ts`).
- The separate nodes media path returns `FILE:<path>` text rather than an image block (`src/agents/tools/nodes-tool-media.ts`).
- macOS falls back to Peekaboo unless CUA is allowed and selected (`apps/macos/Sources/OpenClaw/ComputerControlProvider.swift`).
- CUA plugin: `extensions/cua-computer/openclaw.plugin.json` (`enabledByDefault: true`, described as experimental). Gateway computer service still requires the plugin entry to be enabled. CUA driver client uses unrestricted session permission, with session TTL 3600s and idle TTL 300s (`extensions/cua-computer/src/driver-client.ts`).
- Windows/Linux CUA action lists drop `hold_key` and `wait`, and non-Linux drops mouse-down/up (`extensions/cua-computer/src/driver-result.ts`). Snapshot handling asserts the primary display (`extensions/cua-computer/src/commands.ts`).
- Human desktop viewing uses `/desktop/observe` (`src/gateway/desktop/observe-bridge.ts`). That stream is not the model screenshot path.
- Optional `extensions/logbook` can capture periodic screenshots and is disabled by default. It is a journal pipeline, not live model awareness.

**Documented behavior**

Browser docs describe a managed Chromium profile separate from the user’s personal profile. Computer-use docs describe screenshot, click, type, and node `computer.act` / `screen.snapshot`. Docs state that after computer control is authorized, individual actions do not ask for approval.

**Limitations**

No browser or desktop action was performed. Source inspection found on-demand model screenshots and a separate human desktop observer. Continuous authorized visual awareness for the acting model was not found.

**LocalPilot relevance**

These are the closest upstream capabilities to LocalPilot’s desktop operation goals. Approval granularity is a material gap relative to LocalPilot’s consequential-action sign-off requirement.

### Device discovery and pairing

**Source inspection**

- Device identity uses Ed25519 keys: `src/infra/device-identity.ts`.
- Device pairing: `src/infra/device-pairing.ts` and related device-pairing store files.
- Channel pairing store: `src/pairing/pairing-store.ts`. Pending channel requests expire after 1 hour, with at most 3 pending (`src/pairing/pairing-store-model.ts`).
- Device pairing join-code helpers also live under `src/pairing/join-code.ts`. Device pairing state and TTL live under `src/infra/device-pairing*.ts`. Pending device requests expire after 5 minutes (`src/infra/device-pairing-state.kernel.ts`).
- Local handshake pairing can auto-approve unless `autoApproveLocal === false` or the connection is remote (`src/gateway/server/ws-connection/handshake-auth-helpers.ts`).
- Bonjour client browse type: `_openclaw-gw._tcp` in `src/infra/bonjour-discovery.ts`. Default mDNS mode is `minimal` (`src/gateway/server-discovery-runtime.ts`). Plugin: `extensions/bonjour/index.ts`.

**Documented behavior**

Discovery docs describe Bonjour/mDNS, Tailscale names, manual addresses, and SSH tunnels. Pairing docs require device approval and a separate command-surface approval for nodes. Loopback connections can be auto-approved.

**Limitations**

No device was paired. mDNS was not observed on the network.

**LocalPilot relevance**

Cryptographic device identity and explicit pairing are relevant. Auto-approval on loopback or trusted CIDRs needs a LocalPilot-specific trust review.

### Messaging channel adapters

See `docs/research/openclaw-messaging-analysis.md`.

### Network configuration

**Source inspection**

- Bind modes and host resolution: `src/gateway/net.ts`.
- TLS certificate handling: `src/infra/tls/gateway.ts`. Loaded TLS options set `minVersion: "TLSv1.3"`.
- Docker Compose publishes Gateway port 18789 and starts with `--bind ${OPENCLAW_GATEWAY_BIND:-lan}`.
- Compose comments mention `host.docker.internal` for host-side Ollama/LM Studio.

**Documented behavior**

Ordinary hosts default to loopback. Containers default to LAN bind and require auth. Remote access docs prefer Tailscale or VPN, or an SSH tunnel.

**Limitations**

HTTP/2 was not found as the Gateway HTTP server implementation. The inspected Gateway server uses Node HTTP/HTTPS. HTTP/2 appears in other code, for example APNs (`src/infra/push-apns-http2.ts`).

**LocalPilot relevance**

TLS and configurable bind are relevant. LocalPilot must not copy a localhost-only product architecture, and HTTP/2 remains an investigation item.

### Authentication and authorization

**Source inspection**

- `src/gateway/auth.ts` handles token, password, and trusted-proxy modes, rate limiting, and origin checks.
- If auth mode is token and no token is configured, `src/gateway/startup-auth.ts` generates a 24-byte hex token in memory and does not persist it (`persistedGeneratedToken: false`).
- Tailscale Funnel requires password auth and loopback bind (`src/gateway/server-runtime-config.ts`).
- Operator admission rules are described in `src/gateway/AGENTS.md` (`decideOperatorAdmission`, `TurnGrant`).
- Non-loopback bind without auth is rejected in `src/gateway/server-runtime-config.ts`.

**Documented behavior**

Docs list token/password, trusted-proxy, Tailscale identity, and a `none` mode that must not be used on untrusted networks.

**Limitations**

Auth was not exercised at runtime.

**LocalPilot relevance**

Shared-secret and pairing models are relevant. LocalPilot requires authenticated privileged control and approvals outside the model.

### Sandboxing and approval mechanisms

**Source inspection**

- Sandbox mode defaults to `"off"` when unset: `src/agents/sandbox/config.ts`.
- Core sandbox backends are `docker`, `podman`, and `ssh`. Default backend id is `docker` when a backend is resolved (`src/agents/sandbox/config-contract.ts`).
- When sandbox Docker config is resolved, defaults include `readOnlyRoot: true`, `network: "none"`, and `capDrop: ["ALL"]` (`src/agents/sandbox/config.ts`).
- Sandbox browser defaults to `enabled: false`. Podman refuses sandbox browsers (`src/agents/sandbox/docker-backend.ts`).
- When sandboxing is on, `DEFAULT_TOOL_DENY` includes `browser` and `computer` (`src/agents/sandbox/constants.ts`).
- Exec approval defaults: `DEFAULT_SECURITY = "full"` and `DEFAULT_ASK = "off"` in `src/infra/exec-approvals-config.ts`. Persistence: `src/infra/exec-approvals-store.ts`.
- Plugin approval RPC exists (`src/gateway/server-methods/plugin-approval.ts`). Default plugin approval timeout is 120 seconds (`src/infra/plugin-approvals.ts`). Computer-use source does not request per-action approval.

**Documented behavior**

Sandboxing is off by default. The Gateway itself always runs on the host. Exec approvals can be requested. Computer-use docs state that per-action approval is not requested after computer control is authorized.

**Limitations**

No sandbox container was started.

**LocalPilot relevance**

Sandbox backends are relevant for tools, but desktop control on a real user session cannot be fully sandboxed away. LocalPilot needs explicit human sign-off for consequential actions.

### Scheduling and task persistence

**Source inspection**

- Cron/automation service: `src/cron/service.ts` and `src/cron/store.ts`.
- Default cron store path helper still names `cron/jobs.json`: `src/cron/store/paths.ts`. Durable jobs are stored in SQLite table `cron_jobs` (`src/cron/store/schema.ts`).
- Restart catch-up tests exist: `src/cron/service.restart-catchup.test.ts`.

**Documented behavior**

Automations run inside the Gateway, survive restarts, and can deliver to channels or webhooks. Missed jobs have documented catch-up limits.

**Limitations**

No job was scheduled or recovered at runtime.

**LocalPilot relevance**

Persistent scheduled work is relevant. LocalPilot also needs procedure execution state, not only cron prompts.

### Installation and distribution

**Source inspection**

- npm bin: `openclaw.mjs`
- Installers: `scripts/install.sh`, `scripts/install.ps1`
- Native apps under `apps/`
- Update code under `src/update/`

**Documented behavior**

Install paths include installer script, npm/pnpm/bun, source, Docker, Nix, and desktop apps.

**Limitations**

Nothing was installed. Installer side effects were not observed.

**LocalPilot relevance**

A downloadable installer is a product requirement. OpenClaw’s current UX is developer-oriented.

### Docker support

**Source inspection**

- `Dockerfile`, `docker-compose.yml`, `docker-entrypoint.mjs`
- Compose drops `NET_RAW` and `NET_ADMIN`, sets `no-new-privileges`, and bind-mounts state directories
- Healthcheck uses `dist/docker-healthcheck.js`

**Documented behavior**

Official images exist at `ghcr.io/openclaw/openclaw`. Sandboxing is separate from running the Gateway in Docker.

**Limitations**

No image was built or run. Native desktop control from inside Docker remains an open question for later phases.

**LocalPilot relevance**

Docker is appropriate for some services. Desktop observation and input likely still need native OS capabilities.

### Logging, diagnostics, and recovery

**Source inspection**

- Logging entry: `src/logging.ts` and subsystem loggers.
- Doctor command sources under `src/commands/`.
- Health routes are defined in `src/gateway/gateway-http-route-contracts.ts`.
- Gateway boot lifecycle: `src/infra/gateway-boot-lifecycle.ts`. Crash-loop breaker trips after 3 unclean boots in 5 minutes (`src/infra/gateway-boot-lifecycle.kernel.ts`).
- Optional diagnostics plugins: `extensions/diagnostics-otel/`, `extensions/diagnostics-prometheus/`. The Prometheus route `/api/diagnostics/prometheus` is registered with `auth: "gateway"`.

**Documented behavior**

Docs describe `openclaw doctor`, `openclaw gateway status`, `/healthz`, `/startupz`, and `/readyz`. Official docs also mention an optional version check that can be turned off.

**Limitations**

No Gateway logs or health endpoints were queried.

**LocalPilot relevance**

Structured diagnostics and recovery are required. Telemetry defaults must be reviewed against LocalPilot’s local-by-default constraint.

## Inspection limits

- Runtime behavior was not verified.
- Tests in the upstream tree were not executed.
- Plugin installation, onboarding, and channel login were not performed.
- The clone is blob-filtered; all files for the selected tag were checked out.
- This audit does not constitute a security review of OpenClaw for production reuse.
