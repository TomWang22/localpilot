# Complete-record gated continuation preparation

Date: 2026-12-29
Status: executed. The accepted continuation failure is preserved in `docs/research/complete-onboarding-record-execution-continuation-result.md`. Outcome classification and dispatch-time cell execution are implemented and tested. One approved supervised gated continuation was run and is recorded in `docs/research/complete-onboarding-record-gated-continuation-result.md`. That continuation blocked on the first pending cell. This preparation record is preserved.

## Accepted failure

Two findings were accepted separately.

1. Model protocol failure: Molty reused a stale observation for `type`, then sent `return` despite the failed type and empty editor.
2. Controller outcome-classification defect: `not_started` and `dispatched_unverified` were treated identically.

Extraction, planning, header canonicalization, and skill development were not reopened. The persisted canonical plan remains the execution source.

## Prepared live surface

Runtime-verified on 2026-12-29:

- Numbers window `New-Hire-Onboarding-Register-WORKING`, pid 89335, window_id 17686.
- A3 independently observed as `Felix Ortega`. B3–Q3 empty.
- Inline editor closed.
- All 17 headers independently observed, including `notes`.
- Working and original workbook SHA-256 both `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Skill SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Unused session `agent:main:dashboard:53ec197c-35b4-4881-8fb0-75beb1f94b74` / `3d032d38-6687-4b19-8805-cc02c82ea357`.
- Desktop override is enabled on this session only. The failed continuation session desktop override is cleared.
- Model `qwen3:4b-instruct`, context 16384, unused token count 0.
- Fresh mutation lease `ae5fd7b8f3af48638089a11e759788ba`, owner `main`, row 3, preserve A=`Felix Ortega`, writable B–Q, expires 2026-12-29 12:58:30 EST.
- Desktop MCP now starts `scripts/desktop_dispatch_gate.py` in front of the same complete-record adapter. A local initialize/`tools/list` check returned `observe` and `act`.
- Seeded task store contains the preserved assembled extraction and canonical plan, stage `execute`, state `pending`. The first pending cell is B, `employee ID`.
- Approval file `execution-gated-continuation/approval.json` is present and not granted.
- `scripts/run_complete_record_eval.py` refused to start without operator approval.

On start, the controller will execute the persisted plan one cell at a time. It will not request another extraction or planning run. The dispatch gate will enforce the verified cell sequence before adapter dispatch.

## Required operator approval

Do not start until the operator grants approval.

1. Confirm Numbers is still showing `New-Hire-Onboarding-Register-WORKING`, A3 is `Felix Ortega`, the inline editor is closed, and the workbook hashes are unchanged.
2. Confirm lease `ae5fd7b8f3af48638089a11e759788ba` is still active. If it has expired, renew it with the same complete-record `lease-window` command.
3. Confirm session `agent:main:dashboard:53ec197c-35b4-4881-8fb0-75beb1f94b74` is unused and is the only session with the desktop override.
4. Grant approval by writing `execution-gated-continuation/approval.json` with `"granted": true` and `"task_id": "complete-register-record"`.
5. Start the controller with the command below. Do not send a separate Control UI assignment. Do not disable Gateway authentication. Open the session from the authenticated Control UI sidebar if watching is needed.

```bash
PROFILE="/Users/tom/localpilot-upstream/openclaw-explore"
BK="$PROFILE/backups/onboarding-register-20261228/complete-record"
CONT="$BK/execution-gated-continuation"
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
export LOCALPILOT_SESSION_KEY="agent:main:dashboard:53ec197c-35b4-4881-8fb0-75beb1f94b74"
export LOCALPILOT_TEACHING_PATH="$PROFILE/workspace/teaching/TEACH-002.txt"
export LOCALPILOT_OPENCLAW_NODE="/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin/node"
export LOCALPILOT_OPENCLAW_ENTRY="/Users/tom/localpilot-upstream/openclaw-eval-0b1/runtime/node_modules/openclaw/openclaw.mjs"
export LOCALPILOT_TURN_TIMEOUT=300
export LOCALPILOT_CELL_TARGET_PATH="$CONT/cell-target.json"
python3 /Users/tom/localpilot/scripts/run_complete_record_eval.py
```

The objective remains a complete, saved, independently verified 17-column employee record.

Prepared evidence is under:

`../localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/complete-record/execution-gated-continuation/`
