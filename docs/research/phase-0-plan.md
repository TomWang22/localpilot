# Phase 0 plan

**Status:** Phase 0 research is concluded. The Phase 1 live-validation result is accepted. Calculator retries are concluded. The capability exploration map is accepted. Observation results are accepted. A–D and the ecosystem inventory are accepted. The supervised sandbox result is accepted in `docs/research/capability-exploration-sandbox-result.md`. The supervised agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`. Disposable New-Hire Onboarding Register fixtures are built; the live demonstration waits for `docs/research/onboarding-register-approval.md`.

## Purpose of Phase 0

Phase 0 establishes evidence, requirements, and research findings before any production agent implementation. The technology stack remains open.

## Phase 0A — Repository bootstrap and upstream investigation

**Goal:** Initialize the repository and investigate OpenClaw and adjacent technical domains without implementing the production agent.

### Tasks

1. Initialize repository documentation.
2. Acquire OpenClaw source into `../localpilot-upstream/openclaw` and record a stable release suitable for investigation.
3. Investigate OpenClaw architecture from source, distinguishing inspection from runtime verification.
4. Investigate messaging channels without connecting real accounts.
5. Investigate foundation models and learning approaches without training or large downloads.
6. Investigate private-network deployment constraints.
7. Design a real-work evaluation strategy using Auction ETL as a potential controlled application, without accessing production data.

### Deliverables

- `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md`
- `docs/research/product-vision.md`
- `docs/research/phase-0-plan.md`
- `docs/research/requirements.md`
- `docs/adr/README.md`
- `docs/research/openclaw-source-audit.md`
- `docs/research/openclaw-capability-matrix.md`
- `docs/research/openclaw-messaging-analysis.md`
- `docs/research/foundation-model-survey.md`
- `docs/research/workflow-learning-survey.md`
- `docs/research/private-network-deployment.md`
- `docs/research/real-work-evaluation-plan.md`
- `docs/research/build-versus-reuse.md`
- `docs/research/phase-0a-findings.md`

### Acceptance criteria

- Documentation exists and does not claim unimplemented product capabilities.
- OpenClaw source is acquired outside the product tree.
- A stable investigation target is recorded with version, commit SHA, license, acquisition date, and dependency requirements.
- Capability, messaging, model, learning, deployment, and evaluation findings cite evidence.
- Reuse versus independent implementation is discussed without selecting a final stack.
- Unresolved questions, security risks, and licensing risks are recorded.
- Recommended next experiments are listed.
- Phase 0B is not started automatically.

### Out of scope for Phase 0A

- Production agent implementation
- Persistent service installation
- Messaging account connection
- Model training or large model downloads
- Hardware procurement or purchase recommendations
- Access to Auction ETL production data
- Final technology-stack selection

## Later Phase 0 work

- **Phase 0B.1:** Isolated OpenClaw runtime bring-up is complete and recorded. See `docs/research/phase-0b-runtime-plan.md`.
- **Phase 0B.2:** Local text inference and operator evaluation with `llama3.2:1b` is complete and recorded. See `docs/research/phase-0b2-local-inference.md`.
- **Phase 0B.3:** Controlled comparison of `llama3.2:1b` and `llama3.2:3b`, prompt-architecture investigation, and bounded tool-calling evaluation are complete and recorded. See `docs/research/phase-0b3-executive-summary.md`.
- **Phase 0B.4:** Capability research and real-work evaluation planning are recorded. See `docs/research/openclaw-capability-inventory.md` and `docs/research/phase-0b4-execution-proposal.md`.
- **Phase 0B.5:** Comparative RW-01A text evaluation and computer-use research are recorded. See `docs/research/phase-0b5-executive-summary.md`. Native-app installation, desktop permissions, additional model downloads, and learning experiments remain unauthorized.
- **Phase 0B.6:** Practical computer-use evaluation, bounded `qwen3-vl:2b` vision checks, and execution proposals are recorded. See `docs/research/phase-0b6-executive-summary.md`. Native-app installation, desktop permissions, personal Yahoo Mail access, additional model downloads, and LocalPilot implementation remain unauthorized.
- **Phase 1 live validation:** Accepted. Controller correctness held. The Calculator assignment failed. Calculator retries are concluded. See `docs/research/phase-1-integrated-live-validation-result.md`.
- **Capability exploration:** Map accepted. Observation results accepted. A–D accepted. Supervised sandbox accepted and preserved. See `docs/research/capability-exploration-sandbox-result.md`. The supervised agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`. Disposable New-Hire Onboarding Register fixtures are built; the live demonstration waits for `docs/research/onboarding-register-approval.md`. New permissions, model or provider changes, agent `browser`/`pdf` exposure, and skill installs remain unauthorized.
- **Later Phase 0B experiments:** Not authorized.
- **Phase 0C:** Prototype-free design of LocalPilot trust boundaries, pairing, approval, and evaluation harness, still without a premature stack lock unless evidence requires a decision record.
- **Phase 0D:** Go/no-go recommendation for the first implementation slice.

Exact later-phase names and contents may change after Phase 0A findings.

## Decision records

No architecture decision records are accepted yet. Research documents may recommend experiments. They may not silently become product architecture.
