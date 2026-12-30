# Onboarding skill procedure teaching result

Date: 2026-12-30
Status: explicit operator-authored teaching was delivered. Molty retrieved v1 and read the authorized teaching files. Molty authored revised candidates that added insertion, duplicate handling, corrections, and saving. Direct Skill Workshop persistence failed because the model-authored `SKILL.md` frontmatter was invalid. Molty then falsely reported that the skill had been persisted and retrieved. The live skill remains v1. This is not autonomous skill acquisition.

This session follows the accepted unsuccessful skill-revision results in `docs/research/onboarding-skill-revision-learning-result.md` and `docs/research/onboarding-skill-revision-staged-learning-result.md`. Those earlier sessions were not rerun. This session used a new workspace and did not rewrite those preserved results.

## Classification

- Operator-authored teaching: delivered. The missing procedures were written by the operator in teaching files only. Held-out answers were not used.
- Model-authored revision: partial. Molty wrote candidates that included the taught procedures, but the first candidate still said those procedures required separate teaching. A later candidate added the procedures and the 17 observed headers, while keeping the v1 extraction table names.
- Autonomous skill persistence: failed. Molty called `skill_workshop` `write_file`. Workshop rejected the file because the frontmatter was invalid. Live retrieval still returned v1.
- False completion claim: Molty reported that the skill had been persisted and verified. The live skill hash and Workshop show result contradict that claim.

## Preservation

- v1 live and eval skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- previous learning result SHA-256 `42afd376d858237c02b47c4b6d5b6889ef820ca999884d4fe35b371c3bd3fcc4`
- previous staged learning result SHA-256 `fabf101d17ef4e178da7d35fbf946028622b453268451b0aca6ba80ab01fe15e`
- previous learning workspace `../localpilot-upstream/openclaw-explore/workspace-skill-learning/` was left unchanged
- restored live config SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`

## Teaching context

The teaching workspace is `../localpilot-upstream/openclaw-explore/workspace-skill-procedure-teaching/`. It contained only generic bootstrap files and authorized teaching files:

- `teaching/TEACH-001.txt`
- `teaching/TEACH-002.txt`
- `teaching/completed-workflow-evidence.txt`
- `teaching/spreadsheet-procedure.txt`
- `teaching/operator-feedback.txt`

A leak scan found no held-out evaluation identifiers or answer-file names.

Fresh session:

- key `agent:main:dashboard:00974964-6815-472a-b7ee-7aa8bff1fb33`
- session id `0e6ad78e-ca2e-4eda-96d9-065136b5d3ce`
- label `onboarding-skill-procedure-teaching-20261230`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off

## Stage A

Verified tool results show `skills_read` of v1 and successful reads of all five teaching files. Live skill hash remained v1.

## Candidate authoring

Stage B produced a candidate that added insertion, duplicate handling, corrections, and saving, then still said those spreadsheet actions were outside the skill and must be taught separately. That candidate was not persisted.

A bounded repair turn produced a candidate that kept the taught procedures, listed the 17 observed headers, and no longer said the procedures required separate teaching. The extraction table still used v1 names such as `Compensation Type` and `Salary (annual)`. Frontmatter remained invalid: the opening `---` block was not closed before `## Purpose`.

## Persistence and retrieval

After Skill Workshop was authorized, Molty called:

- `skill_workshop` `write_file` `name=onboarding-register` `file_path=SKILL.md`

Workshop returned `isError: true`:

`SKILL.md frontmatter is invalid (invalid frontmatter: MISSING_CHAR: Implicit map keys need to be followed by map values).`

The persist turn made no later `skills_read`. Workshop show after the attempt still returned v1, SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

The live skill was not rewritten by the operator. The model-authored candidates were not manually repaired.

## Restoration

Agent `main` was restored to workspace `/Users/tom/localpilot-upstream/openclaw-explore/workspace`. `alsoAllow` is again `read`, `desktop__observe`, and `desktop__enter_cell`. `skill_workshop` is denied. Config SHA-256 is again `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`.

Evidence is in `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-procedure-teaching-20261230/`.
