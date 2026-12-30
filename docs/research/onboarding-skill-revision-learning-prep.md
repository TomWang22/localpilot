# Onboarding skill revision learning-session preparation

Date: 2026-12-29
Status: executed. The live result is recorded in `docs/research/onboarding-skill-revision-learning-result.md`. The workshop did not persist a revision.

This session is for Molty to revise the existing `onboarding-register` skill from the completed teaching workflow. The operator and coding agents must not write the learned procedure.

## Current skill

- Live path: `../localpilot-upstream/openclaw-explore/state/agents/main/agent/workshop-skills/onboarding-register/SKILL.md`
- SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- The skill still says spreadsheet insertion, saving, duplicates, and corrections require separate teaching.

## Session constraints

- Fresh unused session. Do not reuse a completed teaching or evaluation session.
- Model `ollama/qwen3:4b-instruct`, context 16384.
- Authorize `skills_read`, `read` of authorized teaching sources, and `skill_workshop` for this session only.
- Do not authorize desktop mutation, workbook writes, browser access to evaluation messages, or evaluation answers.
- Do not include research documentation, Cursor hints, precomputed plans, or manually supplied field values.
- Prompt Molty to revise the skill itself. Do not paste a replacement `SKILL.md`.

Prepared prompt, stored outside Molty workspaces:

`../localpilot-upstream/heldout-eval-answers/learning-session-prompt.txt`

## Execution

The approved learning session was run. Molty retrieved v1 and attempted Skill Workshop updates. No revision was persisted. The live skill hash remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`. Temporary workshop authorization was restored. The held-out evaluation was not run.
