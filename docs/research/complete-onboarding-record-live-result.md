# Complete onboarding-record live result

Date: 2026-12-29
Status: accepted. One approved supervised live execution was run. The controller blocked. The assignment did not succeed. The failures are classified separately below.

The approved task was `complete-register-record`: one complete Felix Ortega register row from `TEACH-002` on row 3, preserving the existing name cell and leaving missing or inapplicable values blank. The LocalPilot complete-record controller coordinated the assignment. No per-field operator prompts were sent. No cells were filled by the operator. The learned skill was not rewritten. Evaluation answers were not injected.

## Preflight

Runtime-verified before launch:

- Numbers window `New-Hire-Onboarding-Register-WORKING`, pid 89335, window_id 17686.
- A3 independently observed as `Felix Ortega`. B3 through Q3 empty.
- Inline editor closed.
- Working and original workbook SHA-256 both `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Session `agent:main:dashboard:b1eb4003-b56b-416f-85a9-da2305da092d` / `63304dd2-8999-4aca-9d5c-9a56e6dfe287` unused, and the only desktop-authorized session.
- Lease `5ff21c9452444210babdf92916dde8c3` active for owner `main`, mutate, row 3, preserve A=`Felix Ortega`, writable B–Q.
- Driver pid 81233, bounded, complete-record policy SHA-256 `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0`.
- Independent header observation returned all 17 headers, including `notes`.
- Evaluation file remained outside the Molty workspace. Controller prompts contained no evaluation answers.
- Model `ollama/qwen3:4b-instruct`, context 16384.

Viewport note: previous navigation left column A slightly offscreen for targeting. A3 and the `name` header remained in the accessibility observation. Writable columns B–Q were onscreen. Restoring the left viewport would have hidden `notes` and removed complete 17-header observation, so the current viewport was kept.

## Run

The controller started at 2026-12-29 10:24:00 EST and ended at 10:24:56 EST. Runner exit code 0. Task state `blocked`.

The first controller prompt asked Molty to retrieve the saved skill, read `teaching/TEACH-002.txt`, observe the workbook headers, and return one JSON plan. Molty then:

1. Called `read` on `teaching/TEACH-002.txt`. The tool returned the full teaching message, including `Felix Ortega (E-1408)`, Inventory Clerk, Operations, part-time, 2027-01-14, 22.50 USD per hour, weekly, Mei Chen, Newark warehouse, and scheduled orientation.
2. Called `skills_read` on `onboarding-register`. The v1 skill was returned. The skill was not rewritten.
3. Called `desktop__observe` for table row 1. All 17 headers A–Q were returned, outcome `verified_success`.
4. Called `desktop__observe` for table row 3. A3 was `Felix Ortega` and B3–Q3 were empty, outcome `verified_success`.
5. Returned JSON covering all 17 observed headers.

No `desktop__act` call was made. No navigation key was used. No cell mutation occurred.

Provider-visible tools on the live session were exactly `desktop__act`, `desktop__observe`, `read`, `session_status`, and `skills_read`. The assignment message landed in the intended session.

Context remained within 16384. The final planning step used 6074 prompt tokens and 6270 total tokens. Pre-prompt estimate route was `fits`, with no overflow. Cumulative session input tokens were 24740 across the tool loop. Assignment output tokens recorded by the controller were 337.

## Plan and block

The returned plan was:

```json
{"plan": {"table_row": "3", "headers": ["name", "employee ID", "job title", "department", "employment type", "start date", "salary", "hourly rate", "compensation basis", "currency", "pay frequency", "bonus", "manager", "location", "onboarding status", "source email identifier", "notes"], "data": {"name": "Felix Ortega", "employee ID": "", "job title": "", "department": "", "employment type": "", "start date": "2027-01-14", "salary": "", "hourly rate": "22.50", "compensation basis": "", "currency": "", "pay frequency": "", "bonus": "", "manager": "Mei Chen", "location": "Newark warehouse", "onboarding status": "scheduled orientation", "source email identifier": "", "notes": ""}}}
```

Independent re-validation after the run confirmed the controller reasons:

- Plan skill must be `onboarding-register`.
- Plan `table_row` must be `3` at the validated top level.
- Plan must contain 17 cells.

The controller extracted the top-level object, which contained only `plan`. It did not persist a plan, did not enter execute stage, and blocked with `The returned plan failed structured validation.`

The controller plan prompt asked for one JSON plan covering every observed header. It did not name the validator schema `skill`, `table_row`, and 17 `cells` with `table_col`, `header`, `action`, and `value`. That prompt/schema gap is recorded as an observed limitation. It was not repaired during the live run.

Separately from the schema failure, the returned field values omitted several facts that the `read` result had already supplied: employee ID, job title, department, employment type, compensation basis, currency, pay frequency, and source email identifier. The plan preserved the name and included start date, hourly rate, manager, location, and onboarding status. Salary, bonus, and notes were blank. Those omitted values were not corrected.

## Post-run verification

Runtime-verified after the block:

- A3 remained `Felix Ortega`. B3 through Q3 remained empty.
- Working and original workbook hashes remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Skill hash remained unchanged.
- Controlled export was not attempted, because execute stage was never reached.
- Independent evaluation comparison was not attempted, because the row was never completed.
- Lease `5ff21c9452444210babdf92916dde8c3` was released. `lease.json` is absent. The driver remains bounded.

Evidence is preserved under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/`

including `tasks/complete-register-record.json`, `evidence/live-run/`, and the adapter observe records for the live lease.

## Classification

The controller correctly stopped before mutation. Progress was preserved: the open Numbers document still contains only the previously accepted `Felix Ortega` name cell on row 3. The complete 17-column record was not created. This is not a successful assignment.

The failures are classified separately:

1. **Controller/model output-contract mismatch.** The controller asked for one JSON plan and did not communicate the exact `plan.py` schema. Molty returned a nested `plan` object with `headers` and `data`. The validator requires top-level `skill`, `table_row`, and 17 `cells` with `table_col`, `header`, `action`, and `value`. The controller blocked on that schema mismatch.
2. **Incomplete extraction or field mapping despite successful access to the source email.** The `read` result contained the teaching facts, including employee ID, job title, department, employment type, compensation, currency, pay frequency, and source identifier. The returned plan left those fields blank while preserving the name and mapping start date, hourly rate, manager, location, and onboarding status.

Those two failures are independent. Schema failure alone would have blocked even a complete mapping. Incomplete extraction would have produced a wrong row even if the schema had been accepted. Neither failure is repaired by substituting evaluation answers.
