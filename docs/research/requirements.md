# Requirements

**Status:** Phase 0A research requirements. These are intended product requirements, not verified LocalPilot features.

Requirement IDs are stable for later traceability. Implementation status for every product requirement is **not implemented**.

## Product requirements

| ID | Requirement |
| --- | --- |
| PR-001 | The product is downloadable and individually operated. |
| PR-002 | Each installation can run on a private network independently of other installations. |
| PR-003 | The product does not depend on a particular IP address. |
| PR-004 | The product does not depend on a particular development machine. |
| PR-005 | The product does not require an external inference provider. |
| PR-006 | The product does not require a mandatory centralized service. |
| PR-007 | The product can maintain authorized live visual awareness of the desktop. |
| PR-008 | The product can operate real applications using mouse and keyboard. |
| PR-009 | The product can use locally hosted foundation models. |
| PR-010 | The product can learn procedures from natural-language explanations. |
| PR-011 | The product can learn procedures from demonstrations. |
| PR-012 | The product can practice learned procedures under human supervision. |
| PR-013 | The product can execute validated procedures autonomously on real tasks. |
| PR-014 | The product retains local knowledge and approved corrections. |
| PR-015 | The product can communicate through existing messaging platforms. |
| PR-016 | The product supports specialized plugins. |
| PR-017 | Consequential actions require human sign-off. |
| PR-018 | Nontechnical users must eventually be able to install and operate the product. |
| PR-019 | Foundation-model inference, private knowledge, and screenshots remain local by default. |

## Security and trust requirements

| ID | Requirement |
| --- | --- |
| SR-001 | Privileged computer-control services are never exposed without authentication. |
| SR-002 | Permissions and human approvals are enforced outside the foundation model. |
| SR-003 | External documents, websites, and messages are treated as untrusted input. |
| SR-004 | Device identity and pairing use cryptographic authentication. |
| SR-005 | Network communication on the private network is designed for TLS; HTTP/2 is investigated. |
| SR-006 | Restricted external network access is a supported deployment posture. |
| SR-007 | Secrets are not stored in the product repository. |
| SR-008 | Audit logs exist for approvals, computer-control actions, and authentication events. |
| SR-009 | Recovery from failed tasks, crashes, and interrupted procedures is designed explicitly. |

## Deployment requirements

| ID | Requirement |
| --- | --- |
| DR-001 | Dynamic IP configuration is supported. |
| DR-002 | Private DNS or another non-hardcoded service discovery method is supported. |
| DR-003 | Docker is usable where appropriate without losing native OS capabilities required for desktop control. |
| DR-004 | Persistent local storage is supported. |
| DR-005 | Local or LAN-based inference is supported. |
| DR-006 | No hardcoded IP addresses or network ranges appear in product defaults. |
| DR-007 | A localhost-only architecture is insufficient for the product as a whole. |

## Learning requirements

| ID | Requirement |
| --- | --- |
| LR-001 | Demonstration-based procedural learning is investigated independently of model fine-tuning. |
| LR-002 | Structured workflow extraction is investigated. |
| LR-003 | Persistent local knowledge is investigated. |
| LR-004 | Supervised practice is investigated. |
| LR-005 | Autonomous execution occurs only after validation. |
| LR-006 | LoRA, supervised fine-tuning, and distillation are researched as possible later improvements. |

## Evaluation requirements

| ID | Requirement |
| --- | --- |
| ER-001 | Real-work evaluation uses a separate test deployment and dedicated test data. |
| ER-002 | The agent observes a real graphical application. |
| ER-003 | The agent learns a procedure from an explanation or demonstration. |
| ER-004 | The agent practices under supervision. |
| ER-005 | The agent executes the procedure on unseen records. |
| ER-006 | The agent verifies resulting application state. |
| ER-007 | The agent stops for human approval where required. |
| ER-008 | Independent application or database verification establishes ground truth. |
| ER-009 | Auction ETL production data is not used during this investigation. |

## Engineering requirements

| ID | Requirement |
| --- | --- |
| EN-001 | Evidence precedes architectural decisions. |
| EN-002 | Implementation is incremental and independently verifiable. |
| EN-003 | Test results, model responses, interactions, and benchmarks are never fabricated. |
| EN-004 | Architecture decision records, reproducible tests, structured logs, and runbooks are maintained as the product grows. |
| EN-005 | Failures, limitations, assumptions, and unresolved risks are documented. |
| EN-006 | Phase advancement requires acceptance criteria and approval. |

## Open requirement questions

These questions remain unresolved in Phase 0A until investigation produces evidence:

- Which messaging channels can be supported without public inbound network exposure?
- Which local models are sufficient for screenshot understanding, GUI grounding, and tool calling on later-selected hardware?
- Which OpenClaw capabilities, if any, can be reused under acceptable license and security constraints?
- How should demonstration learning be represented without assuming fine-tuning?
- What approval UX is acceptable for nontechnical users?
