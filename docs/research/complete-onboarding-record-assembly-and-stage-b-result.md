# Complete onboarding-record assembly and Stage B result

Date: 2026-12-29
Status: accepted. The planning retry failure is accepted and preserved in `docs/research/complete-onboarding-record-planning-retry-result.md`. Two bounded corrections were implemented. The preserved extraction was revalidated before any new model run. The assembled record passed independent validation. Stage B was then run without mutation authorization and blocked on structured plan validation. The assembled extraction passed 17 of 17. Both Stage B plans matched all 17 expected column values. The remaining blocker is redundant column prefixes in header metadata. Execution continuation was not prepared at that time.

## Accepted retry classification

The retry value-only extraction score was 16 of 17. The remaining problems were metadata ownership and a misplaced compensation status enum.

## Bounded corrections

LocalPilot planning was updated without changing the desktop adapter, model, context limit, or learned skill:

- `source_email_identifier` was removed from the model-generated extraction schema. The controller now supplies that field from trusted ingestion metadata and records provenance that the value came from infrastructure.
- Compensation normalization is limited to one case: `compensation_basis` has the same explicitly supported category in both status and value, and the quoted evidence supports that category. Status is then normalized to `present`. The raw response and transformation are preserved. Contradictory, ambiguous, and unsupported cases are rejected. There is no generic invalid-status fallback.
- Schema-constrained generation was not used. The existing LocalPilot Gateway client has no schema-constrained output path that could be enabled without a larger provider change.
- Evaluation answers were not used as assembly input. Returned values were not replaced with evaluation answers.

Offline LocalPilot tests: 79, OK.

## Preserved-extraction revalidation

The preserved retry extraction was assembled with the corrected architecture before Stage B.

Raw model extraction accuracy, scored against the operator-only evaluation file:

- Status-aware: 15 of 17. Mismatches: compensation basis, source email identifier.
- Value-only: 16 of 17. Mismatch: source email identifier.

Structural normalization: succeeded. Raw `compensation_basis` remained status `hourly` and value `hourly`. The assembled fact became status `present` and value `hourly`. The quoted evidence contained `per hour`.

Infrastructure-supplied metadata: `source_email_identifier` was set to `TEACH-002` from ingestion metadata. Provenance recorded `owner=controller`, `source=ingestion_metadata`, and `origin=message_identity`. The raw model value `staffing@localpilot.example` was preserved and not used.

Final assembled record accuracy: 17 of 17. Structural validation and source grounding both passed.

## Stage B

Runtime-verified on 2026-12-29 from 10:45:23 to 10:47:07 EST:

- Session `agent:main:dashboard:c8f7f523-9dc1-4180-b8f2-63ec55d57a3d` / `44a52f36-9998-4cf5-bf46-d6398d28d701` started unused.
- Desktop override was false. No session had desktop authorization.
- Independent observation used observe-only lease `dc187434415f45d097ae63d79fa6d822`. Mutation was not authorized.
- Headers A–Q were independently observed. A3 remained `Felix Ortega`. B3–Q3 remained empty.
- Model `qwen3:4b-instruct`, context 16384. Session input tokens 7971. Output tokens 749. Total tokens 8720.
- Stage B used the validated assembled facts. Evaluation answers were not placed in the prompt.

Molty returned a 17-cell plan and one repair. Both plans used headers such as `A name` instead of the independently observed header `name`. Strict validation rejected all 17 headers. The controller blocked with `The returned plan failed structured validation.` No plan was persisted.

Independent column-value comparison against the operator-only evaluation file matched 17 of 17 values on both returned plans, including blank salary, bonus, and notes. Those values were not written to the spreadsheet. Schema validity failed, so Stage B did not pass.

## Closeout

A3 remains `Felix Ortega`. B3–Q3 remain empty. Working and original workbook hashes remain `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The learned skill hash remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`. The observe-only lease was released. Planning approval is closed.

Because Stage B did not pass, continuation into the complete-record execution controller was not prepared. The objective remains a complete, saved, independently verified 17-column employee record.

Retry evidence remains under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/planning-retry/`

Stage B evidence is preserved under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/planning-stage-b/`
