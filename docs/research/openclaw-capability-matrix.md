# OpenClaw capability matrix

**Target:** OpenClaw `v2026.12.21` at commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`  
**Evidence:** source inspection unless noted. Phase 0A runtime verification was not performed. Phase 0B.1 later verified isolated Gateway bring-up only; see `docs/research/phase-0b1-runtime-evidence.md`.

Status meanings:

- **Present in source:** implementation files exist for the capability.
- **Documented:** official or in-tree docs describe the capability.
- **Unverified:** not executed in Phase 0A.
- **Gap:** LocalPilot need is not met by inspected evidence.

| LocalPilot need | OpenClaw evidence | Status | Notes for LocalPilot |
| --- | --- | --- | --- |
| Gateway / local control plane | `src/gateway/server.ts`, `server-http.ts`, WebSocket transport | Present in source; documented; unverified | Default host bind is loopback |
| Agent turn lifecycle | `src/agents/embedded-agent-runner/` | Present in source; unverified | Includes transcripts, hooks, abort/recovery machinery |
| Model provider abstraction | `packages/ai` transports, `src/llm/stream.ts`, provider plugins | Present in source; documented | `src/provider-runtime` is retry helpers only |
| Local foundation models | `extensions/ollama`, `lmstudio`, `llama-cpp`, `vllm`, `sglang`, `omlx`, `apple-fm` | Present in source; documented | ONNX is a decision classifier, not a chat model. Several local defaults use `127.0.0.1` |
| Tool calling | `src/agents/tools/`, Gateway tool resolution | Present in source; unverified | Policy must stay outside the model |
| Memory / persistent knowledge | `MEMORY.md`, `extensions/memory-core` | Present in source; documented | Docs say memory does not enforce policy |
| Skills / workflow instructions | `SKILL.md` tools, `extensions/skill-workshop` | Present in source; documented | Instruction files, not GUI demonstration learning |
| Plugins | `src/plugins/loader.ts`, `openclaw.plugin.json` | Present in source; documented | Plugins run in-process on the Gateway |
| Browser control | `extensions/browser` with Playwright/CDP | Present in source; documented | Managed profile; SSRF guards are not a full firewall |
| Native computer interaction | `computer-tool.ts`, Peekaboo, `extensions/cua-computer` | Present in source; documented | Per-action approval not required after authorization. Win/Linux CUA is primary-display limited |
| Live desktop awareness | On-demand `computer` screenshots; human `/desktop/observe` stream; optional logbook | Partial; unverified | Model vision is on-demand. Continuous model awareness was not found |
| Device discovery | `extensions/bonjour`, `_openclaw-gw._tcp` | Present in source; documented | Discovery is not authentication |
| Device pairing | Ed25519 identity, `src/infra/device-pairing.ts` | Present in source; documented | Local auto-approve exists. Device pending TTL is 5 minutes. `src/pairing/pairing-store.ts` is channel pairing; `src/pairing/join-code.ts` is a device join-code helper |
| Messaging adapters | Channel plugins listed in messaging analysis | Present in source or external plugin; unverified | No accounts connected |
| Network configuration | bind modes, TLS helpers, Docker LAN bind | Present in source; documented | HTTP/2 Gateway server not found |
| Authentication / authorization | `src/gateway/auth.ts`, operator admission | Present in source; documented | `auth.mode=none` is unsafe off-loopback |
| Sandboxing | `src/agents/sandbox/`, default mode `off` | Present in source; documented | Gateway remains on host |
| Approvals | exec approval store; channel approval handlers | Present in source; documented | Desktop control approval granularity differs from LocalPilot requirement |
| Scheduling / persistence | `src/cron/`, SQLite `cron_jobs` | Present in source; documented | `jobs.json` remains a path helper. Cron is not procedure validation |
| Installation / distribution | npm package, install scripts, native apps | Present in source; documented | Installers not executed |
| Docker | `Dockerfile`, `docker-compose.yml` | Present in source; documented | Desktop control from containers unverified |
| Logging / diagnostics / recovery | logging, doctor, health endpoints | Present in source; documented | Runtime recovery unverified |
| Private-network independent install | LAN bind, Bonjour, Tailscale docs | Partial | Docs prefer Tailscale/VPN for remote access; localhost default remains |
| Human sign-off for consequential actions | Exec/plugin approvals; computer-use docs | Partial | Computer use docs describe one-time authorization, not per consequential GUI action |
| Demonstration-based procedural learning | Skill Workshop / skills | Gap relative to LocalPilot | No verified demonstration-to-validated-procedure pipeline |
| Nontechnical operator UX | Onboarding CLI and Control UI docs | Partial; unverified | Current product is aimed at developers and power users |

## Reuse candidates

These OpenClaw areas are the strongest reuse candidates, subject to later runtime experiments and license/security review:

- Gateway session and channel routing
- Plugin and provider interfaces
- Local model provider plugins
- Pairing and device identity
- Browser automation
- Skill file format
- Docker packaging patterns

## Independent implementation candidates

These LocalPilot requirements are not established by Phase 0A evidence:

- Demonstration-based procedural learning with supervised practice and independent verification
- Consequential-action approval outside the model for GUI workflows
- Nontechnical installation, pairing, and recovery
- Private-network deployment that does not depend on Tailscale or hardcoded addresses
- Evaluation harness with independent application/database ground truth
- Product-level restricted egress and local-only screenshot/knowledge handling as default product policy

## Matrix limits

This matrix does not score quality, performance, or security. It records presence of implementation evidence only.
