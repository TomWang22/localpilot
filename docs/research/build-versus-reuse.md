# Build versus reuse

**Phase:** 0A recommendation only. No final stack is selected. No fork decision is made.

## Decision standard

A component should be reused only if later experiments show that it meets LocalPilot’s product and security requirements with acceptable license, isolation, and operability costs.

Phase 0A evidence is sufficient to identify candidates. It is not sufficient to adopt OpenClaw as the LocalPilot product.

## OpenClaw license

OpenClaw `v2026.12.21` is MIT licensed. MIT permits reuse with notice. It does not remove the need to review third-party licenses of dependencies, plugins, models, and messaging integrations.

The WhatsApp path uses Baileys. Native computer-use plugins may include additional licenses. Those were not fully inventoried in Phase 0A.

## Candidates for reuse or close study

| Area | Why it may be reusable | What still must be proven |
| --- | --- | --- |
| Gateway and session routing | Mature local control plane with channel plugins | Private-network defaults, nontechnical operations, runtime stability |
| Plugin SDK | Extensibility for channels, providers, and tools | Isolation of untrusted plugins |
| Local model providers | Ollama, llama.cpp, LM Studio, vLLM and related plugins | Screenshot, tool-call, and recovery quality |
| Pairing and device identity | Ed25519 identity and approval stores | Product pairing UX and revocation |
| Browser automation | Playwright-based managed browser | Fit with desktop-wide observation |
| Skill files | Local, reviewable procedure text | Whether they can represent validated GUI procedures |
| Docker packaging | Existing Gateway container path | Native desktop control and restricted egress |
| Cron/task persistence | Existing scheduled work | Procedure execution state and approval-aware recovery |

## Areas that likely require independent LocalPilot implementation

| Area | Reason |
| --- | --- |
| Product UX for nontechnical operators | OpenClaw is currently a developer/power-user system |
| Demonstration-based procedural learning | No verified OpenClaw pipeline from GUI demonstration to validated procedure |
| Supervised practice and independent verification | Not established by OpenClaw source inspection |
| Consequential GUI action approval | Computer-use docs describe authorization followed by actions without per-action approval |
| Local-by-default privacy policy | OpenClaw can use hosted models and public messaging platforms |
| Private-network product topology | OpenClaw defaults to loopback on hosts and documents Tailscale/VPN for remote access |
| Evaluation harness | LocalPilot-specific ground-truth checker for Auction ETL test data |
| Restricted egress | Not a demonstrated default product control |

## Fork, embed, or reimplement

Possible later strategies:

1. **Study OpenClaw and reimplement selected ideas** in an independent LocalPilot codebase.
2. **Embed or wrap OpenClaw** as an upstream runtime behind a LocalPilot control and approval layer.
3. **Fork OpenClaw** and modify Gateway, approvals, and UX.

Each strategy has costs:

- Reimplementation: slower start, clearer product boundaries.
- Embedding: faster experiments, inherited complexity and security surface.
- Fork: ability to change defaults, plus ongoing merge burden.

Phase 0A does not choose among these strategies.

## Messaging reuse caution

Official bot APIs with outbound delivery are more compatible with private-network deployment than unofficial or webhook-required channels. Even official APIs send message content through a third party.

LocalPilot should treat messaging as optional. Privileged control should have a local paired path.

## Model and OCR reuse

Downloadable models and OCR engines can be reused as inference components without adopting OpenClaw. Model and OCR choice remain open. Auction ETL documentation mentions OCR workflows, but Phase 0A did not establish a required OCR engine for LocalPilot.

## Licensing and security risks

- MIT reuse still requires NOTICE/license compliance.
- Plugin code runs in the Gateway process.
- Desktop control is high privilege.
- Unofficial messaging integrations create terms and account risk.
- Local models may carry non-Apache licenses or gated terms.
- Installers and daemon services can persist on a user machine.
- OpenClaw’s large dependency set expands the supply-chain surface.

## Recommended next experiments

These are Phase 0B candidates, not started here:

1. Isolated OpenClaw Gateway start on a disposable environment, with no messaging accounts, to verify bind, auth, pairing, and health behavior.
2. Local model smoke test against one small downloadable model, measuring tool-call and screenshot support.
3. Browser-only observation of a disposable test page, without Auction ETL production access.
4. Paper prototype of procedure records, approval gates, and independent verification for the evaluation plan.
5. License inventory of OpenClaw dependencies and candidate models.

Do not start these experiments as part of Phase 0A completion.
