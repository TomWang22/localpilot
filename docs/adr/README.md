# Architecture decision records

Architecture decision records (ADRs) capture durable LocalPilot decisions after evidence exists.

## Status

ADR-0001 is accepted. Phase 0A research documents are not decision records.

- [ADR-0001: Phase 1 thin execution controller](ADR-0001-phase1-execution-controller.md)

## When to write an ADR

Write an ADR when a choice would constrain later implementation, including:

- Trust boundaries and approval enforcement
- Device identity, pairing, and transport
- Inference locality
- Persistence and knowledge storage
- Plugin isolation
- Messaging channel support
- Reuse versus independent implementation of third-party components
- Evaluation ground-truth method

Do not write an ADR merely to record an investigation note.

## Format

Each ADR should include:

- Title and identifier (`ADR-0001`, and so on)
- Status: proposed, accepted, superseded, or rejected
- Context
- Decision
- Evidence
- Consequences
- Alternatives considered
- Unresolved risks

## Numbering

Use sequential identifiers. Do not reuse identifiers.

## Relationship to phases

Phase 0A must not choose the final technology stack prematurely. An ADR that selects a stack, messaging provider set, or model family requires Phase 0A findings and later approval.
