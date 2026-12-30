# Complete onboarding-record execution continuation preparation

Date: 2026-12-29
Status: executed. The accepted execution failure is preserved in `docs/research/complete-onboarding-record-execution-result.md`. The initiation inspection is in `docs/research/complete-onboarding-record-execution-initiation-inspection.md`. Controller-managed incremental GUI execution is implemented and tested. One approved supervised continuation was run and is recorded in `docs/research/complete-onboarding-record-execution-continuation-result.md`. That continuation blocked on the first pending cell. This preparation record is preserved.

## Accepted failure

The persisted canonical plan was already validated. The failed run skipped extraction and planning. Molty returned a statement of intent and made no tool call. The provider finish reason was `stop`. OpenClaw did not drop a tool call. No cell was mutated.

Extraction, planning, header canonicalization, and skill development were not reopened.

## Incremental execution strategy

The controller now derives pending `enter` operations from the persisted plan, skipping the preserved name cell and required blank cells. It dispatches one bounded cell-entry instruction at a time, using the successful single-cell observe / `double_click` / `type` / `return` pattern. Molty still performs the desktop observation and mutation calls. The controller independently verifies each committed cell and persists its checkpoint before advancing.

A no-tool response gets at most one corrective continuation when independent observation confirms that no mutation occurred. Repeated no-tool responses, uncertain mutations, incorrect values, and unauthorized changes stop the run. The complete row is verified before controlled export, then the saved workbook is independently verified.

LocalPilot tests: 99, OK.

## Prepared live surface

Runtime-verified on 2026-12-29:

- Numbers window `New-Hire-Onboarding-Register-WORKING`, pid 89335, window_id 17686.
- A3 independently observed as `Felix Ortega`. B3–Q3 empty.
- Inline editor closed.
- All 17 headers independently observed.
- Working and original workbook SHA-256 both `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Unused session `agent:main:dashboard:f096b29e-da2e-405f-b00a-d612874784ae` / `1a7ab687-9977-4f9e-9d25-7d7a9097a0da`.
- Desktop override is enabled on this session only. The failed execution session desktop override is cleared.
- Model `qwen3:4b-instruct`, context 16384, unused token count 0.
- Fresh mutation lease `119cc8fdf57d4da3804995da58ce1fdc`, owner `main`, row 3, preserve A=`Felix Ortega`, writable B–Q, expires 2026-12-29 12:36:12 EST.
- Seeded task store contains the preserved assembled extraction and canonical plan, stage `execute`, state `pending`.
- Approval file `execution-continuation/approval.json` is present and not granted.
- `scripts/run_complete_record_eval.py` refused to start without operator approval.

On start, the controller will execute the persisted plan one cell at a time. It will not request another extraction or planning run. The first pending cell is B, `employee ID`.

## Required operator approval

Do not start until the operator grants approval.

1. Confirm Numbers is still showing `New-Hire-Onboarding-Register-WORKING`, A3 is `Felix Ortega`, the inline editor is closed, and the workbook hashes are unchanged.
2. Confirm lease `119cc8fdf57d4da3804995da58ce1fdc` is still active. If it has expired, renew it with the same complete-record `lease-window` command.
3. Confirm session `agent:main:dashboard:f096b29e-da2e-405f-b00a-d612874784ae` is unused and is the only session with the desktop override.
4. Grant approval by writing `execution-continuation/approval.json` with `"granted": true` and `"task_id": "complete-register-record"`.
5. Start the controller with the command below. Do not send a separate Control UI assignment. Do not disable Gateway authentication. Open the session from the authenticated Control UI sidebar if watching is needed.

```bash
PROFILE="/Users/tom/localpilot-upstream/openclaw-explore"
BK="$PROFILE/backups/onboarding-register-20261228/complete-record"
CONT="$BK/execution-continuation"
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
export LOCALPILOT_TASK_STORE="$CONT/tasks"
export LOCALPILOT_APPROVAL_PATH="$CONT/approval.json"
export LOCALPILOT_LEASE_PATH="$BK/adapter/lease.json"
export LOCALPILOT_SESSION_KEY="agent:main:dashboard:f096b29e-da2e-405f-b00a-d612874784ae"
export LOCALPILOT_TEACHING_PATH="$PROFILE/workspace/teaching/TEACH-002.txt"
export LOCALPILOT_OPENCLAW_NODE="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin/node"
export LOCALPILOT_OPENCLAW_ENTRY="/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw/openclaw.mjs"
export LOCALPILOT_TURN_TIMEOUT=300
python3 /Users/tom/localpilot/scripts/run_complete_record_eval.py
```

The objective remains a complete, saved, independently verified 17-column employee record.

Prepared evidence is under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/execution-continuation/`
