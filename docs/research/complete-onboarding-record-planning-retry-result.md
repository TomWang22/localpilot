# Complete onboarding-record planning retry result

Date: 2026-12-29
Status: accepted. The accepted first planning failure is preserved in `docs/research/complete-onboarding-record-planning-result.md`. Bounded corrections were implemented and one planning re-run was executed without mutation authorization. Stage A blocked after one repair. Stage B was not reached. Execution continuation was not prepared. The remaining problems are metadata ownership and a misplaced compensation status enum. The value-only extraction score is 16 of 17.

The first planning failure remains classified separately:

1. Whitespace-sensitive evidence validation.
2. Compensation-basis extraction error.
3. Source-identifier extraction error.

## Bounded corrections

LocalPilot planning was updated without changing the desktop adapter, model, context limit, or learned skill:

- Source-evidence matching now ignores whitespace differences only. Original teaching text and quotations are preserved. Altered numbers, punctuation, and invented quotations remain rejected.
- Regression tests cover line breaks, repeated whitespace, changed numeric values, and invented quotations.
- Trusted source-message identity is supplied as ingestion metadata. The model is no longer asked to infer that identifier from sender information.
- General compensation-basis guidance distinguishes hourly compensation, annual salary, and other explicitly supported forms. The expected employee answer was not supplied.
- The existing one-attempt schema-repair path is used during Stage A as well as Stage B.
- Evaluation answers were not placed in prompts. Returned values were not replaced with evaluation answers.

Offline LocalPilot tests after those corrections: 70, OK.

## Live planning re-run

Runtime-verified on 2026-12-29 from 10:37:05 to 10:39:17 EST:

- Session `agent:main:dashboard:abc75749-848e-451d-a12e-5384fc643b7a` / `57ee7789-e8bb-4a2e-856d-0b48f8fd8c67` started unused.
- Desktop override was false. No session had desktop authorization.
- Provider-visible tools were `read`, `session_status`, and `skills_read`.
- Independent observation used observe-only lease `680a775245454be58935a59ed9d3486f`. Mutation was not authorized.
- Headers A–Q were independently observed. A3 remained `Felix Ortega`. B3–Q3 remained empty.
- Model `qwen3:4b-instruct`, context 16384. Session input tokens 6567. Output tokens 1656. Total tokens 8223.
- Molty called `skills_read` and `read` successfully. No desktop tool was called.
- Teaching-file SHA-256 remained `9cc5a5a1b392d68ab2954247ac9018df8083c3176e87e1f97cafab2bd155cc0a`.

Stage A returned a 17-fact JSON object. The controller issued one Stage A repair. The repaired object was identical to the first extraction. The controller then blocked with `The returned extraction failed structured validation.` Stage B was not started.

## Structural validity

Failed.

The returned object used the required top-level keys and 17 facts. Independent validation failed for two remaining reasons:

- `compensation_basis` used status `hourly`, which is not `present`, `missing`, or `inapplicable`.
- `source_email_identifier` used the From address `staffing@localpilot.example` instead of the trusted ingestion identity.

The earlier whitespace evidence failures did not recur. The long body quotation collapsed the teaching-file line break after `part-time,` and still matched after whitespace normalization.

## Source grounding

Failed.

The quoted teaching-message evidence, including the whitespace-collapsed body sentence, was found in the source after whitespace normalization. Grounding failed because `source_email_identifier` did not use the trusted ingestion metadata identity. The From-line quotation itself was present in the teaching message.

## Independent semantic accuracy

These scores were computed after the run against the operator-only evaluation file. They were not used to alter the returned extraction.

Status-aware extraction score: 15 of 17 fields matched. The mismatches were `compensation basis` and `source email identifier`.

Value-only comparison: 16 of 17 field values matched. `compensation_basis` now carried the value `hourly`, matching the evaluation value, while its status remained invalid. `source email identifier` remained the From address rather than `TEACH-002`.

The remaining extracted values matched, including employee ID, job title, department, employment type, hourly rate, currency, pay frequency, manager, location, and onboarding status. Those values were not injected into prompts and were not written to the spreadsheet.

## Closeout

A3 remains `Felix Ortega`. B3–Q3 remain empty. Working and original workbook hashes remain `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`. The learned skill hash remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`. The observe-only lease was released. Planning approval is closed.

Because Stage A did not pass and the 17 fields did not all match independent evaluation, continuation into the complete-record execution controller was not prepared.

The first planning evidence remains under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/planning/`

Retry evidence is preserved under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/planning-retry/`
