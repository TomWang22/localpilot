# LocalPilot

LocalPilot is a provisional product name for a downloadable, individually operated, private-network AI computer assistant intended for nontechnical users.

Standalone OpenClaw computer-use research is concluded. LocalPilot Phase 1 has implemented a tested execution-controller foundation and a live OpenClaw Gateway client. The supervised live-validation result is accepted: controller correctness held, and the assignment did not succeed. Calculator retries are concluded. The official unassisted held-out evaluation did not succeed. A later input-consistent controller-assisted demonstration is accepted separately. This README does not claim unassisted autonomous assignment success, messaging, or unattended product capabilities.

## Intended product

The long-term product objective is a locally operated assistant that can:

- Maintain authorized live visual awareness of a desktop.
- Operate real applications using mouse and keyboard.
- Use locally hosted foundation models.
- Learn procedures from natural-language explanations and demonstrations.
- Practice learned procedures under human supervision.
- Execute validated procedures autonomously on real tasks.
- Retain local knowledge and approved corrections.
- Communicate through existing messaging platforms.
- Support specialized plugins.
- Require human sign-off for consequential actions.
- Run as an independent installation on a private network.

These are research targets, not current features.

## Current status

| Area | Status |
| --- | --- |
| Product implementation | Phase 1 execution controller and live Gateway client implemented; live-validation result accepted; Calculator retries concluded |
| Repository documentation | Phase 0 research records written; Phase 1 reports recorded; capability exploration map accepted; observation results accepted; A–D and ecosystem inventory recorded; agent-workflow result recorded; onboarding-register retrieval result preserved; official held-out evaluation failure preserved; input-consistent assisted demonstration accepted |
| Upstream investigation (OpenClaw) | Standalone computer-use research concluded; current work maps existing capabilities; OpenClaw remains the reused chat and tool runtime |
| Technology stack | Final product stack not chosen; Phase 1 controller uses Python 3 standard library |
| Hardware recommendation | Deferred |
| Messaging account connections | Not permitted in Phase 0A |
| Model training or large downloads | Not permitted in Phase 0A |

## Design constraints

- Independent installations on different private networks.
- No dependence on a particular IP address, development machine, external inference provider, or mandatory centralized service.
- Foundation-model inference, private knowledge, and screenshots remain local by default.
- Permissions and human approvals are enforced outside the foundation model.
- Privileged computer-control services are never exposed without authentication.
- Engineering decisions require evidence. See `.cursor/rules/engineering.mdc`.

## Repository layout

```text
.cursor/rules/          Engineering principles
docs/adr/               Architecture decision records
docs/research/          Phase 0 research, Phase 1 reports, and capability exploration
docs/runbooks/          Operational runbooks (empty until operations exist)
src/localpilot/         Phase 1 execution controller and live Gateway client
tests/                  Mocked controller tests and Gateway boundary tests
scripts/                Supervised live-evaluation runner
```

Upstream research clones are kept **outside** this product tree, currently at `../localpilot-upstream/`.

## Documentation

- [Product vision](docs/research/product-vision.md)
- [Phase 0 plan](docs/research/phase-0-plan.md)
- [Requirements](docs/research/requirements.md)
- [ADR process](docs/adr/README.md)
- [Contributing](CONTRIBUTING.md)
- [Security](SECURITY.md)
- [Agent guidance](AGENTS.md)

### Phase 0A research

- [OpenClaw source audit](docs/research/openclaw-source-audit.md)
- [OpenClaw capability matrix](docs/research/openclaw-capability-matrix.md)
- [OpenClaw messaging analysis](docs/research/openclaw-messaging-analysis.md)
- [Foundation model survey](docs/research/foundation-model-survey.md)
- [Workflow learning survey](docs/research/workflow-learning-survey.md)
- [Private-network deployment](docs/research/private-network-deployment.md)
- [Real-work evaluation plan](docs/research/real-work-evaluation-plan.md)
- [Build versus reuse](docs/research/build-versus-reuse.md)
- [Phase 0A findings](docs/research/phase-0a-findings.md)

### Phase 0B.1 research

- [Phase 0B runtime plan](docs/research/phase-0b-runtime-plan.md)
- [Phase 0B.1 environment inventory](docs/research/phase-0b1-environment-inventory.md)
- [Phase 0B.1 installation runbook](docs/research/phase-0b1-installation-runbook.md)
- [Phase 0B.1 runtime evidence](docs/research/phase-0b1-runtime-evidence.md)
- [Phase 0B.1 operator experience](docs/research/phase-0b1-operator-experience.md)
- [OpenClaw runtime test matrix](docs/research/openclaw-runtime-test-matrix.md)
- [Phase 0B.2 proposal](docs/research/phase-0b2-proposal.md)

### Phase 0B.2 research

- [Phase 0B.2 local inference](docs/research/phase-0b2-local-inference.md)
- [Phase 0B.2 operator experience](docs/research/phase-0b2-operator-experience.md)
- [Phase 0B.2 network observations](docs/research/phase-0b2-network-observations.md)
- [Phase 0B.2 model benchmark](docs/research/phase-0b2-model-benchmark.md)
- [Phase 0B.2 evidence](docs/research/phase-0b2-evidence/README.md)

### Phase 0B.3 research

- [Phase 0B.3 executive summary](docs/research/phase-0b3-executive-summary.md)
- [Phase 0B.3 model comparison](docs/research/phase-0b3-model-comparison.md)
- [Phase 0B.3 prompt architecture](docs/research/phase-0b3-prompt-architecture.md)
- [Phase 0B.3 tool calling](docs/research/phase-0b3-tool-calling.md)
- [Phase 0B.3 resource observations](docs/research/phase-0b3-resource-observations.md)
- [Phase 0B.3 evidence](docs/research/phase-0b3-evidence/README.md)

### Phase 0B.4 research

- [OpenClaw capability inventory](docs/research/openclaw-capability-inventory.md)
- [OpenClaw computer-use investigation](docs/research/openclaw-computer-use-investigation.md)
- [OpenClaw learning and memory investigation](docs/research/openclaw-learning-memory-investigation.md)
- [OpenClaw messaging investigation](docs/research/openclaw-messaging-investigation.md)
- [OpenClaw deployment investigation](docs/research/openclaw-deployment-investigation.md)
- [OpenClaw product experience](docs/research/openclaw-product-experience.md)
- [Real-work benchmark specification](docs/research/real-work-benchmark-specification.md)
- [OpenClaw build-versus-reuse matrix](docs/research/openclaw-build-versus-reuse-matrix.md)
- [Phase 0B.4 execution proposal](docs/research/phase-0b4-execution-proposal.md)

### Phase 0B.5 research

- [Phase 0B.5 executive summary](docs/research/phase-0b5-executive-summary.md)
- [Phase 0B.5 RW-01A comparative results](docs/research/phase-0b5-rw01a-comparative-results.md)
- [Phase 0B.5 evidence](docs/research/phase-0b5-evidence/README.md)
- [OpenClaw native app execution proposal](docs/research/openclaw-native-app-execution-proposal.md)
- [Local multimodal model survey](docs/research/local-multimodal-model-survey.md)
- [Local multimodal evaluation proposal](docs/research/local-multimodal-evaluation-proposal.md)
- [Demonstration learning survey](docs/research/demonstration-learning-survey.md)
- [Procedural learning evaluation proposal](docs/research/procedural-learning-evaluation-proposal.md)
- [Restricted calculator execution proposal](docs/research/phase-0b5-calculator-tool-proposal.md)

### Phase 0B.6 research

- [Phase 0B.6 executive summary](docs/research/phase-0b6-executive-summary.md)
- [Phase 0B.6 host resource assessment](docs/research/phase-0b6-host-resource-assessment.md)
- [Phase 0B.6 local vision results](docs/research/phase-0b6-local-vision-results.md)
- [RW-01 current-disposition contract](docs/research/rw01-current-disposition-contract.md)
- [RW-01 browser execution proposal](docs/research/rw01-browser-execution-proposal.md)
- [RW-01 native desktop execution proposal](docs/research/rw01-native-desktop-execution-proposal.md)
- [RW-01 Yahoo Mail execution proposal](docs/research/rw01-yahoo-mail-execution-proposal.md)
- [Phase 0B.6 evidence](docs/research/phase-0b6-evidence/README.md)

### Phase 0B.7 research

- [Phase 0B.7 executive summary](docs/research/phase-0b7-executive-summary.md)
- [Phase 0B.7 managed-browser results](docs/research/phase-0b7-managed-browser-results.md)
- [Phase 0B.7 host resource assessment](docs/research/phase-0b7-host-resource-assessment.md)
- [OpenClaw existing-browser attachment survey](docs/research/openclaw-existing-browser-attachment-survey.md)
- [Existing-browser-session benchmark proposal](docs/research/existing-browser-session-benchmark-proposal.md)
- [Browser attachment versus native computer use](docs/research/browser-attachment-vs-native-computer-use.md)
- [RW-01 Yahoo Mail execution proposal](docs/research/rw01-yahoo-mail-execution-proposal.md)
- [Phase 0B.7 evidence](docs/research/phase-0b7-evidence/README.md)

### Phase 1 and capability exploration

- [Phase 1 execution-controller report](docs/research/phase-1-execution-controller-report.md)
- [Phase 1 integrated live-validation result](docs/research/phase-1-integrated-live-validation-result.md)
- [Capability exploration map](docs/research/capability-exploration-map.md)
- [Capability exploration plan](docs/research/capability-exploration-plan.md)
- [Visual-perception approval request](docs/research/capability-exploration-visual-approval.md)
- [Additional-applications approval request](docs/research/capability-exploration-apps-approval.md)
- [Capability exploration observation result](docs/research/capability-exploration-observation-result.md)
- [Next demonstration set](docs/research/capability-exploration-next-demos.md)
- [Next consolidated approval request](docs/research/capability-exploration-next-approval.md)
- [A–D and ecosystem inventory result](docs/research/capability-exploration-ad-result.md)
- [Supervised capability sandbox approval request](docs/research/capability-exploration-sandbox-approval.md)
- [Supervised capability sandbox result](docs/research/capability-exploration-sandbox-result.md)
- [Supervised agent-workflow evaluation](docs/research/capability-exploration-agent-workflow-evaluation.md)
- [Agent-workflow approval request](docs/research/capability-exploration-agent-workflow-approval.md)
- [Agent-workflow evaluation result](docs/research/capability-exploration-agent-workflow-result.md)
- [New-Hire Onboarding Register approval request](docs/research/onboarding-register-approval.md)
- [Onboarding-register persistence milestone](docs/research/onboarding-register-persistence-milestone.md)
- [Onboarding-register fresh-session retrieval result](docs/research/onboarding-register-retrieval-result.md)
- [Onboarding-register GUI exercise preparation](docs/research/onboarding-register-gui-exercise-prep.md)
- [Official held-out evaluation result](docs/research/heldout-eval-live-result.md)
- [Held-out fixture discrepancy](docs/research/heldout-eval-fixture-discrepancy.md)
- [Input-consistent assisted demonstration result](docs/research/heldout-eval-input-consistent-demo-result.md)

## Next step

Phase 0B.7 managed-browser infrastructure and existing-browser research are recorded. Phase 1 offline desktop model replay is recorded in `docs/research/openclaw-phase1-offline-replay-result.md`. An offline teaching experiment is recorded in `docs/research/openclaw-offline-teaching-experiment-result.md`; those results are accepted. A supervised demonstration-and-reuse evaluation is recorded in `docs/research/openclaw-supervised-teach-reuse-result.md`; that failure is accepted. The accepted execution-architecture findings are `docs/research/openclaw-supervised-teach-reuse-execution-architecture.md`. Standalone OpenClaw computer-use research is concluded. The Phase 1 controller report is `docs/research/phase-1-execution-controller-report.md`. The accepted live-validation result is `docs/research/phase-1-integrated-live-validation-result.md`. Controller correctness held. The assignment did not succeed. Calculator retries are concluded. The accepted research map is `docs/research/capability-exploration-map.md`. Observation results are accepted. A–D and the ecosystem inventory are accepted in `docs/research/capability-exploration-ad-result.md`. The supervised sandbox result is accepted in `docs/research/capability-exploration-sandbox-result.md`. The supervised agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`. Baseline invoice and browser assignments did not succeed. Disposable New-Hire Onboarding Register fixtures are built. The independently verified `onboarding-register` persistence milestone is accepted in `docs/research/onboarding-register-persistence-milestone.md`. The fresh-session retrieval result is preserved in `docs/research/onboarding-register-retrieval-result.md`. The one-cell spreadsheet exercise is stopped, and the desktop adapter's targeted observation, `element_id` parameters, failed selection exercise, semantic-targeting extension, accepted live capture, passed semantic selection exercise, and prepared single-cell entry exercise are recorded in `docs/research/desktop-targeted-observation.md`. The evaluation inbox remains withheld. The official unassisted held-out evaluation did not succeed. The later input-consistent controller-assisted demonstration is accepted separately and is not an autonomous evaluation. Phase 2 unguided live trials, another Calculator assignment, another held-out evaluation, further screenshot capture, skill installs, Peekaboo, unattended operation, WhatsApp routing changes, existing personal-session interaction, Chrome extension installation, additional native-app launch, desktop permissions, personal Yahoo Mail access, agent `browser`/`pdf` exposure, managed-browser sessions, and additional model downloads are not authorized.
