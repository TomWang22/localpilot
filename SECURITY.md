# Security policy

LocalPilot is intended to become a private-network computer assistant that can observe a desktop and operate applications. That class of software is high-risk even before any code exists.

## Current security status

LocalPilot Phase 1 implements a local execution-controller foundation and a Gateway client. One supervised live desktop assignment was executed and independently verified as unsuccessful. That result is accepted. Approved window-only Calculator capture, temporary Preview observation, the A–D checks, and the supervised sandbox were executed and then cleaned up. The sandbox result is accepted. Further screenshot capture, additional desktop mutations, native-app permission grants, agent `browser` exposure, managed-browser sessions, and skill installs remain behind later approval. No network service, pairing flow, or production computer-control deployment has been started.

## Reporting

Until a public security contact is established, report suspected issues to the repository owner through the private channel used for this project. Do not file public issues that include exploit details, credentials, private screenshots, or user data.

## Non-negotiable product security principles

These principles constrain future implementation. They are not claims that the controls already exist.

- Privileged computer-control services must not be exposed without authentication.
- Permissions and human approvals must be enforced outside the foundation model.
- External documents, websites, and messages are untrusted input.
- Foundation-model inference, private knowledge, and screenshots stay local by default.
- Independent installations must not depend on a particular IP address, development machine, or mandatory centralized service.
- Device identity, pairing, and transport security must be designed for private networks.
- Host-local IPC is permitted only where justified and access-controlled.
- Consequential actions require human sign-off.

## Research-phase restrictions

During Phase 0A:

- Do not connect real messaging accounts.
- Do not install persistent upstream services without approval.
- Do not run uninspected installation scripts.
- Do not access Auction ETL production data.
- Do not download large models or start training.

## Secrets

Never commit tokens, private keys, session files, or recovery codes. Use local secret storage that is excluded from version control.

## Third-party software

Upstream investigation of OpenClaw and other dependencies does not constitute a security audit of those projects for production use. Licensing, supply-chain, and operational risks must be recorded in research documents before any reuse decision.
