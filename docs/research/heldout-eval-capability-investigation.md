# Held-out evaluation capability investigation

Date: 2026-12-29
Status: investigation and preparation only. The held-out evaluation was not run.

This note records existing capabilities, missing capabilities, and the shortest implementation path for an autonomous held-out onboarding evaluation. It does not authorize GUI execution, skill revision, or evaluation.

## Repository baseline

- Local Git repository had no commits and no remotes before this step.
- Baseline commit `1231326c2ae9d1010982b068d33b7a9dfa76a8b7` on `main`.
- Milestone tag `onboarding-baseline-20261229`.
- No GitHub remote exists. `TomWang22/localpilot` was not found.
- Push and private-repository creation wait for approval.
- Screenshots, logs, trajectory exports, credentials, and held-out answers were excluded from the baseline commit.

## Existing capabilities

### Authorization and model

- Explore Gateway remains loopback `18792` with token auth.
- Standing model `ollama/qwen3:4b-instruct`, context 16384.
- Agent `main` currently allows `read`, `desktop__observe`, and `desktop__enter_cell`.
- Agent `main` currently denies `write`, `edit`, `skill_workshop`, `browser`, `screen`, and `computer`.
- Filesystem tools are `workspaceOnly`.
- Desktop MCP is globally disabled and enabled only by session override.
- Dispatch gate exposes `observe` and `enter_cell`.
- Approval files and desktop leases gate live mutation.

### Scoped filesystem reading

- OpenClaw `read` can read files inside the current agent workspace.
- The live Molty workspace currently contains `teaching/TEACH-002.txt` and does not contain evaluation messages or evaluation answers.
- A read-only files MCP server exists, but it is disabled and currently scoped to `../localpilot-upstream/openclaw-fs-probe`, not the onboarding sources.

### Document observation and verified GUI execution

- The bounded desktop adapter can observe an already-open Numbers window by title.
- Table targeting, row scope, inline-editor ownership, and `desktop__enter_cell` are implemented and were used in the completed teaching execution.
- The controller can checkpoint independently observed cells and refuse unverified mutations.
- Independent saved-workbook verification can decode native Excel dates and compare a saved row.

### Controlled export

- Controller-owned AppleScript export can write only the configured working workbook path and must leave the original workbook hash unchanged.
- That path was used after the completed teaching GUI execution.

## Missing capabilities

### Scoped filesystem discovery

- Live Molty tools do not currently include directory listing or search over an authorized source folder.
- Global `alsoAllow` lists `ls` and files MCP tools, but agent `main` does not currently receive those tools, and the files MCP root is a probe directory.
- Held-out sources are not in the live Molty workspace.

### Opening an existing XLSX from a closed state

- Current capability manifest sets Numbers `launch: false`.
- Policy denies `launch_app` and `invoke_menu`.
- Numbers is currently running with the completed teaching document. That is not a closed-state evaluation start.
- No generic controller operation opens a named XLSX and then binds observation to the resulting window.

### Generic document and window identification

- Observation and leases are bound to a configured window title.
- `execution.py` still hardcodes `New-Hire-Onboarding-Register-WORKING` and row `3`.
- The staged controller contract is still the TEACH-002 complete-record assignment.
- Held-out evaluation needs generic identification of the authorized document and window after open, without a preopened or prepositioned workbook.

### Generic verified execution

- `desktop__enter_cell` is reusable for one authorized cell, but the live complete-record controller supplies onboarding-specific prompts, row scope, and plan values.
- Held-out evaluation must not receive precomputed plans or manually supplied field values.
- A generic execution path should let Molty use the learned skill, source files, and compound GUI tools without new onboarding-specific execution functions.

### Controlled saving from a closed-state evaluation

- Current lease keys are `return`, `tab`, and `right`. Save and export are not Molty-authorized GUI actions.
- Controller export exists, but it is wired to the teaching working-document name and path.
- Independent verification exists, but the live verifier is currently row-3 specific.

## Prepared but not executed

Learning-session preparation:

- Prompt text is stored outside Molty workspaces at `../localpilot-upstream/heldout-eval-answers/learning-session-prompt.txt`.
- The live `onboarding-register` skill remains `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Molty was not asked to revise the skill in this step.

Isolated held-out environment:

- Sources and closed starting workbook: `../localpilot-upstream/heldout-eval/`
- Empty evaluation workspace: `../localpilot-upstream/heldout-eval-workspace/`
- Answers and verifier: `../localpilot-upstream/heldout-eval-answers/`
- Starting workbook SHA-256 `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`
- Answers SHA-256 `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`
- The live Molty workspace does not contain evaluation messages or evaluation answers.

## Shortest implementation path

1. Approve creation of a private GitHub repository and push of `main` plus tag `onboarding-baseline-20261229`.
2. Add generic, authorization-gated capabilities without onboarding-specific execution functions:
   - scoped list/read of an approved source directory
   - open a named XLSX in Numbers from a closed state
   - identify the resulting application window and document
   - observe and execute through existing compound GUI tools
   - controlled save or export plus independent verification
3. Approve and run one learning session in which Molty revises `onboarding-register` itself.
4. After the revised skill is independently retrieved, approve the held-out evaluation.
5. During evaluation, give Molty only the ordinary assignment, authorized source files, the learned skill, and generic execution tools.

Do not run the learning session or the held-out evaluation until approved.
