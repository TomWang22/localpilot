# Phase 0A findings

**Status:** Phase 0A research complete for the current assignment.  
**Runtime verification of OpenClaw:** not performed.  
**Phase 0B:** Phase 0B.1 isolated runtime bring-up is recorded separately. These Phase 0A findings remain source-inspection records.

## Verified findings

1. The LocalPilot repository now contains product documentation, engineering rules, and research records. It does not contain a production agent.
2. OpenClaw was cloned to `/Users/tom/localpilot-upstream/openclaw` at stable release `v2026.12.21`, commit `65b513ad40242d1357f02104f3d2a30d1681f6d6`.
3. The inspected OpenClaw license is MIT.
4. Clone checkout completed on 2026-12-25 20:02 America/New_York (2026-12-26 01:02 UTC). The clone used a blobless checkout and did not install dependencies.
5. OpenClaw is a large TypeScript Gateway application with plugin directories for channels, model providers, browser control, computer use, memory, and skills.
6. The Gateway is the control plane. Default host bind is loopback; Docker Compose binds LAN and requires auth. Start is blocked unless `gateway.mode=local`. Device pairing requests expire after 5 minutes; channel pairing requests expire after 1 hour.
7. Device identity uses Ed25519 keys. Device pairing lives under `src/infra/device-pairing.ts`. `src/pairing/` is channel pairing. Bonjour discovery uses `_openclaw-gw._tcp`.
8. Local chat provider plugins exist for Ollama, LM Studio, llama.cpp, vLLM, SGLang, oMLX, and Apple Foundation Models. ONNX is a decision-classifier plugin, not a chat model. Several local provider defaults use `127.0.0.1`.
9. In the priority set, Telegram is a bundled plugin. Discord, Slack, Teams, WhatsApp, Signal, and iMessage are official install-on-demand plugins whose source is in the repo but excluded from the core package dist. WeChat is an external Tencent plugin with no in-tree runtime. Teams setup docs still say “bundled,” which disagrees with packaging.
10. WhatsApp integration is Baileys-based, not an official WhatsApp Business Cloud API plugin, according to OpenClaw docs and the WhatsApp plugin manifest.
11. Teams, as documented by OpenClaw, requires a public HTTPS webhook.
12. Telegram long polling, Discord Gateway sockets, and Slack Socket Mode do not require a public inbound webhook according to docs and source.
13. Sandbox mode defaults to off. When sandbox Docker config is resolved, defaults include read-only root, network `none`, and drop all capabilities. Unconfigured host exec defaults to security `full` and ask `off`. Computer-use source and docs state that individual desktop actions do not ask for approval after computer control is authorized. Model screenshots are on-demand; continuous model desktop awareness was not found. Windows/Linux CUA snapshot handling is limited to the primary display.
14. The Gateway HTTP server inspected in source uses Node HTTP/HTTPS, not HTTP/2.
15. Auction ETL can serve as a later evaluation application, but only on a separate test deployment with dedicated test data.
16. The investigation host Node version `v22.22.3` does not meet OpenClaw’s declared Node engine range.

## Source references

Primary records:

- `docs/research/openclaw-source-audit.md`
- `docs/research/openclaw-capability-matrix.md`
- `docs/research/openclaw-messaging-analysis.md`

Representative upstream paths:

- `src/gateway/server.ts`
- `src/gateway/net.ts`
- `src/gateway/server-http.ts`
- `src/gateway/auth.ts`
- `src/infra/device-identity.ts`
- `src/infra/device-pairing.ts`
- `src/pairing/` (channel pairing)
- `src/agents/embedded-agent-runner/run.ts`
- `src/agents/tools/computer-tool.ts`
- `src/agents/sandbox/config.ts`
- `extensions/{telegram,discord,slack,msteams,whatsapp,signal,imessage,bonjour,browser,cua-computer,ollama,memory-core,skill-workshop}/`
- `docker-compose.yml`
- `scripts/install.sh`

## Existing capabilities that may be reusable

- Gateway control plane and plugin architecture
- Local model provider adapters
- Pairing and device identity
- Browser automation
- Skill/instruction files
- Docker packaging patterns
- Official bot-API channels with outbound connections

Reuse remains conditional on later runtime experiments and security review.

## Capabilities requiring independent implementation or unproven reuse

- Nontechnical installation, pairing, and recovery
- Demonstration-based procedural learning
- Supervised practice with stored corrections
- Independent verification of application state
- Consequential-action approval for GUI workflows
- Private-network deployment without hardcoded addresses or mandatory overlay networks
- Local-by-default privacy and restricted egress
- Auction ETL evaluation harness on a test deployment

## Unresolved technical questions

- Can OpenClaw run usefully with only local models for screenshot understanding and tool calling?
- How much of OpenClaw’s computer-use path works on the evaluation OS without a public network?
- Can Teams or similar webhook channels be used privately, or should they be excluded?
- What observation APIs are required beyond screenshots for reliable GUI procedures?
- Which licenses among models, OCR engines, and OpenClaw dependencies are acceptable?
- How should LocalPilot separate host-local IPC from LAN protocols?
- What is the safe first runtime experiment that cannot touch production data or install persistent services?

## Security and licensing risks

- OpenClaw is MIT, but plugins, models, and messaging libraries have separate terms.
- Gateway plugins run in-process.
- Desktop control is high privilege and, per OpenClaw docs, is not gated per action after authorization.
- WhatsApp, Signal, and iMessage integrations carry terms and credential risks.
- Teams requires public inbound exposure as documented.
- Installers can create persistent services; they were not run.
- Screenshot, memory, and message content are sensitive local data.
- The published OpenClaw package has a large dependency set.

## Recommended next experiments

Phase 0B should start only after explicit approval. Candidate experiments:

1. Isolated OpenClaw runtime bring-up with no channel logins and no daemon install.
2. Confirm Gateway bind, auth failure modes, pairing, and health endpoints.
3. Local-model smoke test using a small downloadable model.
4. Disposable browser observation test with no Auction ETL production access.
5. Draft procedure schema and approval-gate design for the evaluation plan.
6. Dependency and model license inventory.

No hardware purchase is recommended. No final technology stack is selected.

## What this phase did not do

- Did not implement the LocalPilot agent.
- Did not install OpenClaw or its services.
- Did not connect messaging accounts.
- Did not download or train models.
- Did not access Auction ETL production data.
- Did not start Phase 0B.
