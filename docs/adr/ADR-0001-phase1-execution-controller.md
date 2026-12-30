# ADR-0001: Phase 1 thin execution controller

**Status:** accepted  
**Date:** 2026-12-28

## Context

Standalone OpenClaw computer-use research showed that a taught desktop assignment can end as a successful conversational turn without any desktop tool call. OpenClaw treats a visible assistant reply with stop reason `stop` as turn completion. Independent Calculator, TextEdit, and disk checks are outside that turn result.

The accepted architecture recommendation is a thin LocalPilot execution controller around the existing OpenClaw infrastructure.

## Decision

LocalPilot Phase 1 implements a persistent execution controller in this repository. The controller owns task state, completion, bounded prose-only recovery, mutation tracking, and independent verification.

OpenClaw remains the chat and tool runtime. The existing desktop adapter, lease enforcement, application restrictions, OpenClaw configuration, native Ollama integration, and `qwen3:4b-instruct` stay unchanged.

Phase 1 uses Python 3 and the standard library for this controller foundation. That choice does not select the final LocalPilot product stack.

The controller talks to OpenClaw, desktop observation, lease state, approval, and verification through interfaces. Automated tests use mocks and preserved Gateway JSON. One later approved live evaluation connected those ports to the existing Gateway and desktop path.

## Evidence

- `docs/research/openclaw-supervised-teach-reuse-result.md`
- `docs/research/openclaw-supervised-teach-reuse-execution-architecture.md`
- Preserved assignment reply `Checking the Calculator first.`, stop reason `stop`, 6 output tokens, no desktop tool call

## Consequences

- OpenClaw turn completion is not task completion.
- A prose-only stop on an unfinished task gets at most one continuation, then `blocked`.
- Uncertain mutations are recorded and not blindly retried.
- Learned procedures are guidance objects only. Demonstration capture and skill persistence remain unimplemented.
- Live validation required a later approved proposal. That single evaluation is recorded separately.

## Alternatives considered

- Rely on OpenClaw Goals, progress cards, Workboard, or `strict-agentic`. Those surfaces do not independently verify desktop state on the current Ollama path.
- Switch Ollama to OpenAI-compatible `tool_choice: required`. Native Ollama is the preserved integration, and `/v1` tool calling is documented as unreliable.
- Hardcode Calculator and TextEdit scripts. That would bypass taught procedures.

## Unresolved risks

- The live OpenClaw client preserves lease and adapter enforcement. One supervised assignment still failed independent verification.
- A live tool-using turn can end with stop reason `stop`. The current controller then verifies and blocks if the task is incomplete.
- Required native Ollama tool choice remains unverified.
