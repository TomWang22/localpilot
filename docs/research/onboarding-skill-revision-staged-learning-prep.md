# Onboarding skill revision staged learning continuation preparation

Date: 2026-12-29
Status: accepted. The live result is recorded in `docs/research/onboarding-skill-revision-staged-learning-result.md`. Stage A reads succeeded. Stage B did not produce a substantively improved procedure. Persistence was not attempted.

This continuation follows the accepted unsuccessful skill-revision session in `docs/research/onboarding-skill-revision-learning-result.md`. It uses a clean learning context. The original teaching workspace and v1 skill are preserved.

## Stages

Stage A requires Molty to retrieve v1 and read all four authorized teaching files. Verified read evidence is recorded from tool results.

Stage B asks Molty to author a complete revised skill candidate. Exact-text patching is not required. Live skill replacement is not allowed during candidate authoring.

Stage C investigates the existing Skill Workshop whole-file update capability and its actual schema. If the candidate passes independent validation, the model-authored content is persisted unchanged through an authorized revision operation. v1 remains preserved and provenance is recorded.

## Constraints

- Fresh unused session. Do not reuse the failed learning session.
- Model `ollama/qwen3:4b-instruct`, context 16384.
- Authorize `read` and `skills_read` during Stages A and B.
- Keep `skill_workshop` denied during candidate authoring.
- Keep desktop mutation, workbook writes, evaluation messages, and held-out answers withheld.
- Do not supply a Cursor-authored replacement `SKILL.md` or missing procedural knowledge.
- If Stage A reads fail, or Stage B does not produce a substantively improved procedure, stop and preserve the failure.

Do not run the held-out evaluation.
