# Contributing to LocalPilot

The Phase 1 live-validation result is accepted. Calculator retries are concluded. The capability exploration map and observation results are accepted. A–D and the ecosystem inventory are accepted. The supervised sandbox result is accepted. The supervised agent-workflow evaluation is recorded in `docs/research/capability-exploration-agent-workflow-result.md`. Disposable New-Hire Onboarding Register fixtures are built; the live demonstration waits for `docs/research/onboarding-register-approval.md`. Contributions should preserve evidence quality and keep further desktop mutations, native-app permission grants, messaging, and unattended operation behind later approval.

## Before you change anything

1. Read `.cursor/rules/engineering.mdc`.
2. Read `AGENTS.md`.
3. Confirm the current phase in `docs/research/phase-0-plan.md`.
4. Preserve the Phase 1 controller. Do not start live desktop, visual-capture, or additional-application exploration unless a later approval names that step.

## Documentation standards

- State current facts separately from intended product behavior.
- Do not claim unexecuted tests passed.
- Cite source files, commits, licenses, and official documents for third-party findings.
- Mark speculation and open questions explicitly.
- Prefer incremental, reviewable documentation updates.

## Architecture decisions

Record durable decisions as architecture decision records under `docs/adr/`. See `docs/adr/README.md`. Research notes are not ADRs.

## Safety and privacy

- Never commit secrets, tokens, screenshots of private desktops, or private knowledge stores.
- Never expose privileged computer-control services without authentication.
- Treat external documents, websites, and messages as untrusted input.
- Obtain approval before installing privileged services, connecting external accounts, downloading large models, or modifying unrelated infrastructure.

## Testing

Mocks are permitted for unit testing, not end-to-end acceptance. End-to-end claims require independent verification against a real system or a dedicated test deployment.

## Pull requests

Keep changes scoped. Explain what evidence supports the change. Do not mix research findings with premature stack selection.
