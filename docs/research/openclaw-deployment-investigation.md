# OpenClaw deployment investigation

**Phase:** 0B.4 source, installed-release, and documentation research.  
**Pinned target:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Runtime in this phase:** none. Official installer, daemon, Docker, LAN bind, and native apps were not executed.  
**Prior runtime:** Phase 0B.1 isolated npm-prefix bring-up on loopback.  
**Classifications:** 1 documentation, 2 source, 3 installed availability, 4 runtime, 5 end-to-end, 6 failed, 7 blocked, 8 not investigated.

## Conclusion

OpenClaw can be installed as a Node CLI, a native companion app, or a container. Official docs aim the product at developers, power users, and teams. A nontechnical office worker would still face Node versions, tokens, model-provider choice, plugin installs, and OS permission dialogs.

Private-network deployment is possible in source and docs. Default host bind is loopback. LAN bind requires auth. TLS 1.3 helpers exist. The Gateway HTTP server inspected in source uses Node HTTP/HTTPS. HTTP/2 and HTTP/3 Gateway listeners were not found.

This phase did not recommend hardware purchases.

## Official installation methods

Pinned `docs/install/index.md` documents:

- installer scripts for macOS/Linux/WSL2 and Windows PowerShell
- npm, pnpm, and bun global installs
- local prefix installer
- from-source build
- Docker, Podman, Nix
- macOS `.dmg` / `.zip` app
- Windows Hub app

Classification: 1.

System requirements in that file: Node 24.16.0+ on 24.x, or 26.1.0+. Classification: 1.

Phase 0B.1 installed `openclaw@2026.12.21` into a dedicated prefix with fnm Node `v26.15.1`. The login-shell default remained `v22.22.3`, which cannot run this release. Classification: 4.

The official installer, global install, onboarding wizard, and daemon install were not run. Classification: 8.

A from-source build needs a large Node heap according to install docs. Classification: 1.

## Native applications

| App | Evidence | Classification | Host status |
| --- | --- | --- | --- |
| macOS menu-bar app | `apps/macos`; install docs | 1, 2 | `/Applications/OpenClaw.app` absent |
| Windows Hub | Install docs; separate repo `openclaw/openclaw-windows-node` | 1 | Not investigated on this Mac |
| Linux companion | `apps/linux` | 2 | Runtime 8 |
| iOS / Android nodes | `apps/ios`, `apps/android` | 1, 2 | Runtime 8 |

Computer use on macOS is documented around the signed app and TCC permissions. A CLI-only install is a different operator path.

## Windows and Linux

Install and computer-use docs support Windows and Linux. Windows/Linux computer use is experimental and primary-display limited. Classification: 1.

Pinned installer docs say Linux ARMv7 is unsupported. Classification: 1.

This investigation host is macOS. Windows and Linux runtime are 8.

## Docker

`docs/install/docker.md` describes optional containerized Gateway setup. Docker docs require at least 6 GB RAM for a local source image build. Classification: 1.

`docker-compose.yml` publishes the Gateway port and defaults bind to `lan`. Classification: 2.

Pinned Docker docs say default published images bundle `codex` and `diagnostics-otel`. A `-browser` variant also ships Chromium. Those image claims were not pulled or inspected. Classification: 1 and 8 for image contents.

Unbundled plugins can be added to a source image with `OPENCLAW_EXTENSIONS`, including WhatsApp. Classification: 1. Not executed.

Phase 0B.1 recorded that Docker Hub had no stable `2026.12.21` tag. GHCR remained incompletely verified. Classification: 7 for a pinned stable container comparison.

Desktop control from a container remains unverified and is likely limited by display and permission boundaries. Classification: 8.

## Background services and automatic startup

`docs/cli/gateway/service.md` documents `openclaw gateway install|start|stop|restart|uninstall`. Classification: 1.

Onboarding docs offer to keep the Gateway running in the background. Classification: 1.

Phase 0B.1 confirmed no LaunchAgent was created. Classification: 4.

Installing a persistent service needs later approval. Current authorization leaves this 7.

## Updates and rollback

`docs/install/updating.md` documents update, dry-run, backup-before-update, and rollback. Classification: 1. Not executed. Classification: 8.

`docs/install/updating/automatic-updates.md` says packaged headless nodes update automatically by default. Gateway automatic updates are off by default and are enabled with `update.auto.enabled`. `update.checkOnStart: false` stops automatic update checks. Classification: 1.

Beta `v2026.12.24-beta.1` notes mention safer upgrade rollback. That prerelease is outside the pinned target.

## Local inference setup

Ollama, LM Studio, llama.cpp, vLLM, SGLang, oMLX, and Apple Foundation Model plugins exist in source. Classification: 2. Installed dist includes `ollama`, `llama-cpp`, `lmstudio`, and `vllm`. Classification: 3.

Pinned local-model docs say managed llama.cpp recipes use a 64K context, and the smallest recipe has an 8 GiB host-memory floor. Classification: 1. No hardware purchase is recommended from that floor.

Phase 0B.2 and 0B.3 configured isolated Ollama and completed local text turns. Classification: 4.

Control UI Models page listed cloud providers first. Local discovery was a separate action. Classification: 4 from 0B.1.

llama.cpp docs describe managed local OCR and vision setup, including model downloads, on Linux x64. Those downloads are not authorized. Classification: 1 and 7.

## LAN access, authentication, and TLS

Phase 0A source inspection: default host bind loopback; non-loopback bind requires auth; TLS helpers require TLS 1.3 in `src/infra/tls/gateway.ts`. Classification: 2.

Pinned `docs/gateway/config-gateway.md` lists `gateway.tls.enabled` default `false`. Classification: 1.

Phase 0B.1 runtime: Gateway listened on `127.0.0.1:18791` and `[::1]:18791` only; missing token failed; correct token succeeded. Classification: 4.

LAN bind remains 8 and needs separate approval. Product configuration must not hardcode IP addresses.

Remote-access docs prefer Tailscale, VPN, or SSH tunnel. Classification: 1. That is an operator path, not a LocalPilot requirement.

## HTTP/2 and HTTP/3

`src/gateway/server-http.ts` imports Node `http` and `https` `createServer`. Classification: 2.

A Gateway source search found no HTTP/2 server implementation. The only HTTP/2 string hit was unrelated test text. Classification: 2 absence.

HTTP/3 was not found. Classification: 2 absence / 8 for exhaustive protocol audit.

LocalPilot SR-005 still requires later investigation of HTTP/2. OpenClaw reuse would not currently supply an HTTP/2 Gateway listener.

## Configuration portability, backup, and recovery

State lives under the OpenClaw state directory, overridable by environment. Sessions use per-agent SQLite. Classification: 1 and 2.

`docs/install/backups.md` documents `openclaw backup create` and restore. Classification: 1. Not executed. Classification: 8.

Pinned migration docs say the config file alone is not enough. Model auth, agent profiles, and channel credentials live under the state directory, and a move should copy the entire state directory and workspace. Backups contain credentials. Classification: 1.

`docs/gateway/restart-recovery.md`: a graceful restart records interrupted work and later asks the agent to continue. External effects are not guaranteed exactly once. Classification: 1.

Pinned sub-agent restart docs conflict. `docs/gateway/restart-recovery.md` says a running sub-agent resumes itself after graceful shutdown or a crash. `docs/tools/subagents/operations.md` says that after a crash or `SIGKILL`, a running child is not resumed. Classification: 1 conflict. Runtime 8.

Evaluation isolation used dedicated `OPENCLAW_HOME`, state, config, and workspace paths. Classification: 4 from 0B.1.

## Hardware requirements

Install docs mention Node versions and, for source Docker builds, 6 GB RAM. llama.cpp OCR/vision docs mention model memory budgets for those optional local media models. Classification: 1.

No hardware purchase is recommended.

Host observed in earlier phases: Apple M2 Pro class machine with limited unified memory. Small local models already stressed orchestration quality. Classification: 4 from 0B.3 resource records.

## Licensing and redistribution

Pinned and installed OpenClaw `LICENSE` is MIT, copyright 2026 OpenClaw Foundation. Classification: 2 and 3.

Third-party components need their own review:

| Component | Observed license evidence | Classification |
| --- | --- | --- |
| `@trycua/cua-driver` 0.37.0 | MIT in installed package.json | 3 |
| `playwright-core` 1.66.0 | Apache-2.0 | 3 |
| `clawpdf` 0.3.4 | MIT | 3 |
| WhatsApp / Baileys | Plugin depends on `baileys` `7.0.0-rc14`; lockfile has `libsignal@6.0.0` | 2 |
| Peekaboo Swift package | Present in macOS app; full license inventory incomplete | 8 |

WhatsApp plugin redistribution remains a license and terms risk until the published plugin dependency licenses are inventoried from the actual installed plugin package.

Docker docs say neither Chromium browser distribution is MIT-only and that third-party notices must be preserved. Classification: 1. Image licenses were not inspected.

## Network observations from earlier phases

0B.1 and later starts fetched remote model catalogs and the ClawHub plugin feed. Scheduler jobs for update check and telemetry ran. Packet-level isolation was not proven. Classification: 4 partial.

A local-first product cannot treat “loopback Gateway” as “no outbound network.”

## Unresolved questions

- Does the official installer produce a usable local-only setup without cloud sign-in?
- Can a pinned stable Docker image be obtained from an official registry?
- What outbound destinations remain after catalog and telemetry settings are tightened?
- Can LAN bind be operated with TLS and device pairing without hardcoded addresses?
- Which native-app permissions are mandatory for a nontechnical first run?
