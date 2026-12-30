# Product vision

**Status:** Research draft for Phase 0A. This document describes intended product behavior. It does not describe implemented LocalPilot capabilities.

## Problem

Nontechnical users need help operating computers and applications on their own machines and private networks. Existing assistants often depend on cloud inference, a vendor account, a particular host, or a centralized control plane. Those dependencies conflict with privacy, independent operation, and use on isolated or changing local networks.

## Product

LocalPilot is a downloadable, individually operated AI computer assistant. Each installation belongs to one operator or household/organization network. The assistant is meant to watch an authorized desktop, operate real applications, learn procedures, and communicate through messaging platforms the user already uses.

The provisional name is LocalPilot.

## Intended capabilities

The eventual product should:

1. Maintain authorized live visual awareness of the desktop.
2. Operate real applications using mouse and keyboard.
3. Use locally hosted foundation models.
4. Learn procedures from natural-language explanations and demonstrations.
5. Practice learned procedures under human supervision.
6. Execute validated procedures autonomously on real tasks.
7. Retain local knowledge and approved corrections.
8. Communicate through existing messaging platforms.
9. Support specialized plugins.
10. Require human sign-off for consequential actions.
11. Support independent installations on different private networks.

## What the product must not depend on

- A particular IP address
- A particular development machine
- An external inference provider
- A mandatory centralized service

Secure host-local IPC is permitted where justified. Localhost-only product architecture is not acceptable as the overall design, because independent private-network installations must still discover, pair, and communicate without hardcoded addresses.

## Users

Primary users are nontechnical operators. Installation, pairing, approval, and recovery must eventually be usable without requiring the operator to administer model servers, reverse proxies, or messaging webhooks by hand. That usability target does not reduce the engineering requirement for authentication, authorization, and auditability.

## Learning

Workflow teaching by a user is distinct from foundation-model training. A demonstration should be investigable as structured procedure extraction, persistent local knowledge, supervised practice, and later autonomous execution. Fine-tuning is a possible later improvement, not an assumption for every demonstration.

## Evaluation

A later evaluation should use a real graphical application, a separate test deployment, and dedicated test data. Auction ETL is a candidate controlled evaluation application. Production Auction ETL data must not be used during research.

## Non-goals for the current phase

Phase 0A does not implement the agent, choose the final stack, purchase hardware, connect messaging accounts, or train models.
