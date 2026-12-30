# Complete onboarding-record controller implementation

Date: 2026-12-29
Status: implemented and prepared. One approved supervised live execution was later run and blocked; see `docs/research/complete-onboarding-record-live-result.md`.

The approved deliverable remains one complete Felix Ortega register row from `TEACH-002`, covering all 17 workbook columns, with missing or inapplicable values left blank. Isolated three-field sessions were not prepared.

## What was implemented

LocalPilot now has a staged complete-record controller in `src/localpilot/`:

- `plan.py` extracts and strictly validates a 17-cell JSON plan against independently observed headers and the preserved name cell. Formulas, control characters, wrong headers, wrong row, and a changed preserved name are rejected.
- `register.py` parses Numbers observation text and reads workbook rows without writing cells.
- `evaluation.py` loads operator-only evaluation data and compares a completed row, including required blanks. This data is not placed in model prompts or the execution tool schema.
- `staged.py` persists a validated model plan, checkpoints a cell only after independent observation, resumes by rechecking committed values, continues after incomplete tool turns, and refuses to replay uncertain mutations.
- `save_export.py` exports through a controller-owned destination, then replaces only the configured working workbook path. The original workbook hash must remain unchanged.
- `numbers_live.py` supplies live header/row observation and the Numbers AppleScript Excel export runner.

The Phase 1 `ExecutionController` and its original tests remain in place.

The desktop adapter copy for this assignment is:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/adapter/`

It replaces the three-field `cell_entries` lease with row-3 `row_scope` authorization:

- Preserve column A.
- Allow writes only on row 3, columns B through Q.
- Accept literal cell text up to the existing label bound.
- Reject formulas and control characters.
- Allow `return` for commit and `tab` / `right` for viewport navigation when the inline editor is closed.
- Do not store expected employee values in the lease or tool schema.

The semantic-fields adapter copy and its evidence were left intact.

## Tests executed

Runtime-verified on 2026-12-29:

- LocalPilot suite: 51 tests, OK. This includes the original 32 Phase 1 tests, plan/register/export/staged tests, and a read-only working-workbook integration check.
- Complete-record adapter suite: 76 tests, OK. This includes the copied targeted-observation and semantic-targeting tests plus the new row-scope tests.
- `scripts/run_complete_record_eval.py` refused to start without operator approval.

The new LocalPilot tests were run first and failed because the staged modules did not yet exist. The adapter row-scope tests were then run and failed on missing authorization and navigation. Implementation followed those failures.

## Runtime checks

Read-only and bounded checks, no screenshots:

- Numbers remained PID 89335, window `New-Hire-Onboarding-Register-WORKING`, window id 17686.
- After navigation validation, independent observe showed A3 `Felix Ortega` and empty B3–Q3. The `notes` header was visible.
- Working and original workbook SHA-256 remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Learned skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- A Numbers Excel export to a probe file succeeded and contained A3 `Felix Ortega`. The working and original workbook files were not replaced. Evidence: `complete-record/evidence/export-probe.xlsx`.
- The bounded Cua Driver was restarted with the complete-record policy. Global desktop MCP remains disabled. The live MCP path now points at the complete-record adapter.

Navigation evidence is in `complete-record/evidence/nav-validate/`.

## Prepared live surface

Unused session:

- Key: `agent:main:dashboard:b1eb4003-b56b-416f-85a9-da2305da092d`
- Session id: `63304dd2-8999-4aca-9d5c-9a56e6dfe287`
- Model: `ollama/qwen3:4b-instruct`
- Context remains 16384
- Desktop MCP override is enabled on this session only
- Transcript sequence is 0

The unused three-field retry session `agent:main:dashboard:e728bc24-21f6-4e08-bcce-5a04f32a02ca` had its desktop override cleared and remains unused.

Assignment lease:

- Id: `5ff21c9452444210babdf92916dde8c3`
- Owner `main`, mutate, row 3, 90 minutes
- Expires 2026-12-29 11:49:40 EST
- Keys `return`, `tab`, `right`
- No `cell_entries` and no evaluation answers

Approval file `complete-record/approval.json` is present and not granted.

Evaluation data remains outside the Molty workspace:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/evaluation/teach-002-evaluation.json`

## Remaining limitations

- The live assignment has not been executed. Molty has not yet retrieved the skill, read `TEACH-002`, or entered the remaining cells under this controller.
- The saved skill is still v1. Its mapping names do not match the workbook headers, and it omits `source email identifier` and `notes`. Molty must retrieve v1 and map by observing the actual headers. The skill was not rewritten.
- Navigation key outcomes are `dispatched_unverified`. The controller must observe after each navigation action.
- Adapter observe output is bounded. Header and row observations should be requested separately.
- `left` and `scroll` remain unauthorized. If later navigation hides a needed column, only `tab` and `right` are available.
- Provider-visible tools, including `skills_read`, must be confirmed from the first live trajectory `tools.json`. `tools.effective` is not that surface.
- Independent disk verification can happen only after the controlled export replaces the working workbook.
- The evaluation inbox remains withheld. No mailbox was connected.
- Gateway authentication remains enabled. Open the session from the already authenticated Control UI sidebar. A new-tab `/chat/` URL is the public reader and can show `Conversation unavailable`.
- If the 90-minute lease expires before approval, renew it with the same `lease-window` command before starting.

## Procedure for the supervised complete-record assignment

The live run described below was later approved and executed. Do not start another live run without new operator approval.

1. Confirm Numbers is still showing `New-Hire-Onboarding-Register-WORKING`, A3 is `Felix Ortega`, the inline editor is closed, and the working and original workbook hashes are unchanged.
2. Confirm lease `5ff21c9452444210babdf92916dde8c3` is still active. If it has expired, renew it with the complete-record `desktopctl.sh lease-window` command already used for this preparation. Do not restore the three-field `cell_entries` lease.
3. Confirm session `agent:main:dashboard:b1eb4003-b56b-416f-85a9-da2305da092d` is unused and is the only session with the desktop override. Run `complete-record/check_session.py`. Status `pending` means no newer user message has arrived.
4. Grant approval by writing `complete-record/approval.json` with `"granted": true` and `"task_id": "complete-register-record"`.
5. Start the controller, not a separate Control UI assignment message. The controller sends the staged prompts. Required environment, with paths taken from this machine's existing explore profile:

```bash
export LOCALPILOT_COMPLETE_RECORD_APPROVED=1
export LOCALPILOT_EVALUATION_PATH=.../complete-record/evaluation/teach-002-evaluation.json
export LOCALPILOT_OBSERVE_HELPER=.../complete-record/observe_register.py
export LOCALPILOT_WORKING_XLSX=.../workbook/working/New-Hire-Onboarding-Register-WORKING.xlsx
export LOCALPILOT_ORIGINAL_XLSX=.../workbook/New-Hire-Onboarding-Register.xlsx
export LOCALPILOT_ORIGINAL_SHA256=d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69
export LOCALPILOT_TASK_STORE=.../complete-record/tasks
export LOCALPILOT_APPROVAL_PATH=.../complete-record/approval.json
export LOCALPILOT_LEASE_PATH=.../complete-record/adapter/lease.json
export LOCALPILOT_SESSION_KEY=agent:main:dashboard:b1eb4003-b56b-416f-85a9-da2305da092d
export LOCALPILOT_OPENCLAW_NODE=...
export LOCALPILOT_OPENCLAW_ENTRY=...
# plus the existing OPENCLAW_* Gateway environment, including the token from the secrets file
python3 /Users/tom/localpilot/scripts/run_complete_record_eval.py
```

6. Watch from the authenticated Control UI sidebar if needed. Do not paste a `/chat/` link into a new tab. Do not disable Gateway authentication.
7. The controller must have Molty retrieve `onboarding-register` v1, read `teaching/TEACH-002.txt`, observe the workbook headers, and return a structured plan. Later controller prompts may include that persisted plan. They must not include evaluation answers.
8. After the run, independently observe row 3, confirm the original workbook hash, and compare the working workbook to the evaluation file only after the controlled export. Do not treat Molty's completion claim as success.

Do not start Calculator retries, rewrite the learned skill, write cells through document APIs, access the held-out evaluation inbox, or connect a mailbox.
