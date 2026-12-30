# Complete onboarding-record execution preparation

Date: 2026-12-29
Status: preparation complete. The later approved live execution is recorded in `docs/research/complete-onboarding-record-execution-result.md`. The controller blocked after one execute turn with no tool call. The assignment did not succeed.

## Accepted Stage B classification

The assembled extraction passed 17 of 17. Both Stage B plans matched all 17 expected column values. The remaining blocker was redundant column prefixes in header metadata.

## Header canonicalization

A returned header with a column-letter prefix is accepted only when the prefix exactly matches `table_col` and removing that prefix produces the independently observed header exactly. Canonical execution-plan headers are then taken from the independently observed column mapping. Mismatched prefixes, incorrect headers, ambiguous mappings, duplicate columns, and missing columns are rejected. The original model response and an audit record of each normalization are preserved. Model-generated employee values were not changed. Evaluation answers were not substituted.

Offline LocalPilot tests: 86, OK.

## Offline Stage B revalidation

Both preserved Stage B plans were revalidated against the independently observed headers from the Stage B run and the validated assembled extraction.

- Canonicalization succeeded for both plans. Each plan received 17 header normalizations, such as `A name` to `name`.
- Structural validation passed.
- Consistency with the assembled extraction passed.
- Independent evaluation matched 17 of 17.
- Cell values and actions were unchanged.

The final Stage B repair was persisted as the execution plan, together with the raw model plan and normalization audit.

## Prepared live surface

Runtime-verified on 2026-12-29:

- Numbers window `New-Hire-Onboarding-Register-WORKING`, pid 89335, window_id 17686.
- A3 independently observed as `Felix Ortega`. B3–Q3 empty.
- All 17 headers independently observed.
- Working and original workbook SHA-256 both `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Unused session `agent:main:dashboard:38b24ab6-a505-4f87-80a6-29e9d319d552` / `e905c49b-b0ff-4633-ba9d-0a083b9c305c`.
- Desktop override is enabled on this session only.
- Model `qwen3:4b-instruct`, context 16384, unused token count 0.
- Fresh mutation lease `ee48e3fb2cda4699ae53ea2e81274a6d`, owner `main`, row 3, preserve A=`Felix Ortega`, writable B–Q, expires 2026-12-29 12:20:42 EST.
- Controlled export remains the existing controller-owned working-workbook path. The original workbook hash must remain unchanged.
- Approval file `execution/approval.json` is present and not granted.
- `scripts/run_complete_record_eval.py` refused to start without operator approval.

The seeded task store already contains the validated assembled extraction and canonical plan. On start, the controller will execute that persisted plan rather than request another planning run.

## Required operator approval

Do not start until the operator grants approval.

1. Confirm Numbers is still showing `New-Hire-Onboarding-Register-WORKING`, A3 is `Felix Ortega`, and the workbook hashes are unchanged.
2. Confirm lease `ee48e3fb2cda4699ae53ea2e81274a6d` is still active. If it has expired, renew it with the same complete-record `lease-window` command.
3. Confirm session `agent:main:dashboard:38b24ab6-a505-4f87-80a6-29e9d319d552` is unused and is the only session with the desktop override.
4. Grant approval by writing `execution/approval.json` with `"granted": true` and `"task_id": "complete-register-record"`.
5. Start the controller with the command below. Do not send a separate Control UI assignment. Do not disable Gateway authentication. Open the session from the authenticated Control UI sidebar if watching is needed.

```bash
PROFILE="/Users/tom/localpilot-upstream/openclaw-explore"
BK="$PROFILE/backups/onboarding-register-20261228/complete-record"
EXEC="$BK/execution"
export PATH="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin"
export HOME="/Users/tom"
export OPENCLAW_HOME="$PROFILE/home"
export OPENCLAW_STATE_DIR="$PROFILE/state"
export OPENCLAW_CONFIG_PATH="$PROFILE/config/openclaw.json"
export OPENCLAW_WORKSPACE_DIR="$PROFILE/workspace"
export OPENCLAW_GATEWAY_PORT=18792
export OPENCLAW_GATEWAY_TOKEN="$(tr -d '\n' < "$PROFILE/secrets/gateway.token")"
export OPENCLAW_DISABLE_BONJOUR=1
export OPENCLAW_NO_AUTO_UPDATE=1
export LOCALPILOT_COMPLETE_RECORD_APPROVED=1
export LOCALPILOT_EVALUATION_PATH="$BK/evaluation/teach-002-evaluation.json"
export LOCALPILOT_OBSERVE_HELPER="$BK/observe_register.py"
export LOCALPILOT_WORKING_XLSX="$PROFILE/onboarding-register/workbook/working/New-Hire-Onboarding-Register-WORKING.xlsx"
export LOCALPILOT_ORIGINAL_XLSX="$PROFILE/onboarding-register/workbook/New-Hire-Onboarding-Register.xlsx"
export LOCALPILOT_ORIGINAL_SHA256=d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69
export LOCALPILOT_TASK_STORE="$EXEC/tasks"
export LOCALPILOT_APPROVAL_PATH="$EXEC/approval.json"
export LOCALPILOT_LEASE_PATH="$BK/adapter/lease.json"
export LOCALPILOT_SESSION_KEY="agent:main:dashboard:38b24ab6-a505-4f87-80a6-29e9d319d552"
export LOCALPILOT_TEACHING_PATH="$PROFILE/workspace/teaching/TEACH-002.txt"
export LOCALPILOT_OPENCLAW_NODE="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin/node"
export LOCALPILOT_OPENCLAW_ENTRY="/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw/openclaw.mjs"
export LOCALPILOT_TURN_TIMEOUT=300
python3 /Users/tom/localpilot/scripts/run_complete_record_eval.py
```

The objective remains a complete, saved, independently verified 17-column employee record.

Prepared evidence is under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/execution/`
