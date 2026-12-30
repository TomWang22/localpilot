# Onboarding skill revision staged learning continuation result

Date: 2026-12-29
Status: accepted. Molty successfully retrieved v1 and read the authorized teaching evidence, but did not synthesize a substantively improved reusable procedure. Persistence was not attempted. The live skill remains v1. The rejected candidate was not manually repaired. No further skill-revision session was attempted. The held-out evaluation was not run.

This was one bounded staged learning continuation after the accepted unsuccessful skill-revision session in `docs/research/onboarding-skill-revision-learning-result.md`. It used a clean learning workspace. It did not supply a Cursor-authored replacement `SKILL.md` or missing procedural knowledge. Desktop mutation stayed denied. The original teaching workspace was preserved.

## Preservation

- v1 live skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- preserved copy `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-revision-staged-20261229/pre/onboarding-register.SKILL.md.v1`
- original teaching `AGENTS.md` SHA-256 `b33c246ae5a5d4124ea0759beda212797c333ba591d5e02a0d08dace47baac3f`
- original teaching workspace teaching directory remained `TEACH-002.txt` only
- working workbook SHA-256 `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`
- original and held-out starting workbook hashes remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`

## Clean learning context

The continuation used a separate workspace:

- `../localpilot-upstream/openclaw-explore/workspace-skill-learning`

That workspace contained only generic bootstrap files and the four authorized teaching files:

- `teaching/TEACH-001.txt`
- `teaching/TEACH-002.txt`
- `teaching/completed-workflow-evidence.txt`
- `teaching/operator-feedback.txt`

Agent `main` was pointed at that workspace for the continuation only. `skill_workshop` remained denied during Stages A and B. Desktop tools were denied. Evaluation messages, held-out answers, research notes, and a replacement skill were not placed in the learning workspace.

A fresh unused session was created:

- key `agent:main:dashboard:3ce3d63c-4640-483f-8331-0bff4af649f2`
- session id `ebb44c27-420f-4ad6-82aa-1345c8bb4039`
- label `onboarding-skill-revision-staged-learning-20261229`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off
- session root `/Users/tom/localpilot-upstream/openclaw-explore/workspace-skill-learning`
- tokens 0 before Stage A

The Stage A submitted prompt used the clean learning `AGENTS.md`. It did not contain evaluation messages, research-document procedures, or the original three-field teaching window instructions.

## Stage A

The Stage A assignment required retrieval of v1 and reads of all four authorized teaching files. It also told Molty not to revise or persist a skill in that turn.

Stage A started at 2026-12-29 22:57:11 EST and ended at 22:58:18 EST. Wall elapsed time 66.636 seconds. Agent `durationMs` 44887. Run id `2b0eaf10-b4b1-46e6-aff0-4332520f1a23`.

The first model response contained no visible text. It issued five tool calls in one assistant message:

| Call | Tool | Arguments | Recorded outcome |
| --- | --- | --- | --- |
| `call_13s5gh6s` | `skills_read` | `name=onboarding-register` | succeeded. Returned live v1 |
| `call_w6nhnz24` | `read` | `teaching/TEACH-001.txt` | succeeded. Returned `Identifier: TEACH-001` |
| `call_p6uysa1g` | `read` | `teaching/TEACH-002.txt` | succeeded. Returned `Identifier: TEACH-002` |
| `call_1t3l9vvf` | `read` | `teaching/completed-workflow-evidence.txt` | succeeded. Returned the completed-workflow evidence |
| `call_jfprhb0r` | `read` | `teaching/operator-feedback.txt` | succeeded. Returned the operator teaching feedback |

Verified read evidence is preserved in the Stage A transcript. Stage A retrieval and all four teaching-file reads succeeded.

Molty then ignored the Stage A instruction not to revise. The visible reply authored a candidate `SKILL.md` and asked for `/approve` before persistence. That premature candidate was preserved. The live skill was not replaced.

## Stage B

The Stage B assignment asked Molty to author a complete revised skill candidate and not to patch or replace the live skill.

Stage B started at 2026-12-29 22:58:44 EST and ended at 22:58:51 EST. Wall elapsed time 7.229 seconds. Agent `durationMs` 6048. Run id `c2b89f68-99f3-430b-9406-210c2074220e`.

Molty made no tool call. The visible reply said the candidate had already been authored in the previous message and again asked for `/approve`. Stage B did not write a new complete candidate.

The only model-authored candidate available for inspection is the Stage A premature candidate, preserved at `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-revision-staged-20261229/stage-a/premature-candidate.SKILL.md`.

## Independent candidate inspection

The preserved candidate was inspected without rewriting it.

| Check | Result |
| --- | --- |
| Incorporation of demonstrated workflow capabilities | Failed. The candidate still says insertion and saving require separate teaching. |
| Correct semantic spreadsheet mapping | Failed. It lists the actual 17 headers, then keeps the v1 extraction table with `Compensation Type`, `Salary (annual)`, `Payment Frequency`, and `Bonus Target`. It still omits a working mapping for `source email identifier` and `notes`. |
| Generalization beyond the teaching employee | Passed for hardcoded teaching values. The candidate does not embed the teaching employee names, identifiers, pay, paths, rows, or window identities. It still uses the v1 combined-field example `Senior Analyst, Finance`. |
| Missing-data handling | Present. Unstated fields are left blank. |
| Unsupported claims about untested procedures | The candidate adds `If the message does not clearly state onboarding intent, do not process it.` Unrelated-message handling was not part of the authorized completed-workflow evidence. |
| Hardcoded employee values, paths, rows, or window identities | Not present. |

The candidate is not a substantively improved procedure. The continuation stopped. Cursor did not supply missing procedural knowledge or rewrite the candidate.

## Stage C

The existing Skill Workshop whole-file update capability was investigated and recorded in `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-revision-staged-20261229/stage-c/workshop-write-file-schema.md`.

`write_file` takes `name`, `file_path`, and `content`, and can rewrite `SKILL.md`. The CLI has no whole-file write command. Because the candidate failed validation, no persist operation was run.

Model-authored learning and infrastructure-assisted persistence are separate:

- Model-authored learning: Stage A reads succeeded. The only candidate was authored during Stage A, contrary to the Stage A instruction. Stage B produced no new candidate. The candidate was not substantively improved.
- Infrastructure-assisted persistence: not used.

## Independent retrieval after the continuation

- live skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- workshop show returned the same v1 content and hash
- old hash `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- new hash `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`

## Restoration

Agent `main` was restored to workspace `/Users/tom/localpilot-upstream/openclaw-explore/workspace`. `alsoAllow` is again `read`, `desktop__observe`, and `desktop__enter_cell`. `skill_workshop` is denied. Original teaching `AGENTS.md` and teaching files were unchanged throughout. `qwen3:4b-instruct` was unloaded afterward.

The held-out evaluation was not run.

Evidence is in `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-revision-staged-20261229/`.
