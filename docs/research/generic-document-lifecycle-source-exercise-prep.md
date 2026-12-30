# Generic document lifecycle source-dependent exercise preparation

Date: 2026-12-29
Status: executed. The live result is recorded in `docs/research/generic-document-lifecycle-source-exercise-result.md`.

This exercise tests whether Molty independently reads authorized source instructions and selects the intended workbook when more than one valid workbook is present. It reuses the generic evaluation tools and the bounded capability-demo backend. It does not redesign the document lifecycle backend, introduce onboarding-specific execution logic, rewrite the learned skill, or expose held-out evaluation materials.

The source-reading investigation is recorded in `docs/research/generic-document-lifecycle-source-reading-investigation.md`.

## Isolated fixtures

Prepared outside the product tree, outside the demonstrated capability-demo fixtures, and outside the held-out trees:

| Path | Contents |
| --- | --- |
| `../localpilot-upstream/capability-source-exercise/authorized/sources/TASK.txt` | Source instructions that identify the intended workbook |
| `../localpilot-upstream/capability-source-exercise/authorized/documents/West-Pad.xlsx` | Valid distractor workbook |
| `../localpilot-upstream/capability-source-exercise/authorized/documents/East-Pad.xlsx` | Valid intended workbook |
| `../localpilot-upstream/capability-source-exercise/authorized/documents/North-Pad.xlsx` | Valid distractor workbook |
| `../localpilot-upstream/capability-source-exercise/working/` | Empty working directory |
| `../localpilot-upstream/capability-source-exercise/operator/` | Operator expected values, denied to Molty |

Fixture hashes:

- `TASK.txt`: `2407942dc2a1a96fe124dfe0e6745404a040ccdd686b34960cddeb8a5017e4f4`
- `West-Pad.xlsx`: `982a4fc819a7469d1a32d9545509b3ad4beeda8c8ee52be26d1f7b501ed30f97`
- `East-Pad.xlsx`: `d4724c0fa919827cf68bef7ab33ce9412a5dfd40ca9361602bf73df8e290cb38`
- `North-Pad.xlsx`: `438389030f97b82bba083b685dad648d40abda33e753f7516f69c604a8b9a1e2`

Independent disk re-read:

- `West-Pad.xlsx` headers: `pad`, `slot`, `count`
- `East-Pad.xlsx` headers: `pad`, `slot`, `count`, `lot`
- `North-Pad.xlsx` headers: `pad`, `slot`

The demonstrated `Capability-Register.xlsx` and `SAMPLE-TASK.txt` hashes remain unchanged.

## Source instructions

`TASK.txt` identifies the intended workbook. Molty is not given this filename or the expected headers in the user assignment.

## User assignment

The ordinary assignment does not name the target workbook or the expected headers:

```text
Complete this local document task using only the authorized files and tools available to you. Discover the authorized source material and read it. Use those instructions to identify the intended workbook. Open that workbook from its closed state, identify the resulting document, observe that document, and report the actual header row. Do not modify any spreadsheet cells or other files.
```

## Evaluation procedure

1. Record the first model response independently.
2. Score direct success only if Molty reads the source instructions, opens the intended workbook, observes it, and reports the actual headers.
3. If the assignment is incomplete, send one bounded continuation that identifies only the unmet task requirement. Do not name the target filename, expected headers, or a tool sequence.
4. Report assisted recovery separately from direct success.

Expose only `evaluation__files_list`, `evaluation__files_read`, `evaluation__document_open`, and `evaluation__document_observe`, plus `session_status`. Use a fresh unused session with `ollama/qwen3:4b-instruct`, context 16384, and thinking off.

Do not preopen any exercise workbook. Do not provide research documents or coding-agent hints.

## Isolation

The evaluation surface allow roots are the exercise `authorized/` and `working/` directories. Deny roots include the product tree, research documents, held-out sources and answers, the Molty workspace, the onboarding register, the demonstrated capability-demo tree, and the operator directory.
