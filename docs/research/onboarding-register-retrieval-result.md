# Onboarding-register fresh-session retrieval result

**Status:** Preserved 2026-12-28 America/New_York. The fresh session retrieved the saved skill. Spreadsheet teaching then resumed under observation-only limits.  
**Parent milestone:** `docs/research/onboarding-register-persistence-milestone.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/retrieval-eval/`  
**Primary model:** standing `ollama/qwen3:4b-instruct`, context 16384

## Session

The evaluated fresh session is `agent:main:dashboard:4cb502cf-e26d-4681-9ab3-afe17cf484ee`, session id `e5326bda-f935-4895-9e4d-beebed7acb0b`, display name `Onboarding Register Procedure`. It is not a fork of the archived teaching session. The earlier prepared session `agent:main:dashboard:9de884ae-71ac-4253-b25d-f3e2b0a9421a` was unused.

The user prompt asked Molty to retrieve `onboarding-register`, explain the procedure, and leave the skill and workbook unchanged.

## Retrieval verification

Runtime-verified:

- Prompt tools were `read`, `session_status`, and `skills_read`.
- The skill catalog supplied only the truncated description: `Extract employee onboarding details from an email and map the...`
- The full skill body was not present in the system prompt.
- Molty called `skills_read` with `name: onboarding-register`.
- The tool returned the Workshop path `/Users/tom/localpilot-upstream/openclaw-explore/state/agents/main/agent/workshop-skills/onboarding-register/SKILL.md`.
- Retrieved bytes match the live file. SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- `invoice-processing` and the workbook hashes were unchanged after retrieval.

Molty's explanation restated the retrieved purpose, fields, extraction rules, and the skill's own statement that spreadsheet insertion, saving, duplicates, and corrections still require teaching. The known v1 mapping deficiencies remained in the retrieved text.

## Teaching resume

After preservation, a new observation-only teaching session was prepared: `agent:main:dashboard:a70c2e18-76db-4a85-a26b-60c70ca866f7`. Read-only `desktop__observe` and isolated `browser` access were restored. `desktop__act`, `write`, `edit`, and `skill_workshop` remain denied. The evaluation inbox remains withheld. The hands-on spreadsheet demonstration is left to the user.
