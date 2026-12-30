# Complete onboarding-record planning result

Date: 2026-12-29
Status: accepted. Planning stages were implemented and tested without mutation authorization. Stage A blocked. Stage B was not reached. Execution continuation was not prepared.

The accepted live complete-record failure is preserved in `docs/research/complete-onboarding-record-live-result.md`. Those failures remain classified separately:

1. Controller/model output-contract mismatch.
2. Incomplete extraction or field mapping despite successful access to the source email.

The controller correctly stopped before mutation.

## What changed

LocalPilot planning now uses two stages:

- Stage A asks Molty to retrieve `onboarding-register` v1, read `teaching/TEACH-002.txt`, and return 17 source facts with `present`, `missing`, or `inapplicable` status and source evidence.
- Stage B supplies the independently observed 17 headers, Molty's extracted facts, and the exact `plan.py` schema. Mapped values must stay consistent with the extracted facts. One schema-repair attempt is allowed.

The desktop adapter and model were not changed. Evaluation answers were not placed in prompts. Incorrect or missing values were not replaced with evaluation answers.

Offline LocalPilot tests: 64, OK.

## Live planning test

Runtime-verified on 2026-12-29:

- Session `agent:main:dashboard:4990d255-27f6-440e-87eb-3e8e58a371e2` / `4425cf40-4481-478f-b251-8366ac216e45` started unused.
- Desktop override was false. No session had desktop authorization.
- Provider-visible tools were `read`, `session_status`, and `skills_read`.
- Independent observation used observe-only lease `6c65e7ba8216469a8e89744976c291a9`. Mutation was not authorized.
- Headers A–Q were independently observed. A3 remained `Felix Ortega`. B3–Q3 remained empty.
- Model `qwen3:4b-instruct`, context 16384. Final prompt tokens 5049. Final total tokens 5260. Output tokens 984. Route `fits`.
- Molty called `skills_read` and `read` successfully. No desktop tool was called.

Stage A returned a 17-fact JSON object. Independent schema validation failed because six evidence quotes collapsed a line break in the teaching message:

`Felix Ortega (E-1408) will join as Inventory Clerk in Operations, part-time, beginning 2027-01-14.`

The teaching file contains that sentence with a newline after `part-time,`. The controller requires evidence to appear in the teaching message as quoted.

The controller blocked with `The returned extraction failed structured validation.` Stage B was not started. No schema-repair attempt was used.

## Schema validity and semantic accuracy

These results are reported separately. That separation is the accepted classification of this planning failure.

Whitespace-sensitive evidence validation: failed. The returned object used the required top-level keys and 17 facts, but exact evidence matching rejected the six collapsed quotes. The quoted facts themselves were present in the teaching message; the model joined a line break as a space.

Two genuine semantic extraction errors remain independent of that whitespace check:

- `compensation basis`: extracted as missing, while the teaching message states hourly pay.
- `source email identifier`: extracted as the From address rather than the ingested message identity.

Semantic extraction accuracy, scored after the run against the operator-only evaluation file: 15 of 17 fields matched.

The remaining extracted values matched, including the previously omitted employee ID, job title, department, employment type, currency, and pay frequency. Those values were not injected into prompts and were not written to the spreadsheet.

## Closeout

A3 remains `Felix Ortega`. B3–Q3 remain empty. Working and original workbook hashes remain `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The learned skill hash remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`. The observe-only lease was released.

Because Stage A did not pass, continuation into the complete-record execution controller was not prepared.

Evidence is preserved under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/planning/`
