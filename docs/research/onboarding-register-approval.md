# Approval request: New-Hire Onboarding Register demonstration

**Status:** Persistence milestone accepted 2026-12-28 America/New_York. See `docs/research/onboarding-register-persistence-milestone.md`. The original request below is preserved. The retrieval evaluation has not started.  
**Preserved prior result:** `docs/research/capability-exploration-agent-workflow-result.md`  
**Environment:** `/Users/tom/localpilot-upstream/openclaw-explore/onboarding-register/`  
**Primary model:** standing `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved

The browser and invoice evaluation is complete and preserved. Baseline invoice and browser assignments did not succeed. Temporary tool, browser, invoice, and model changes were restored. This request does not repeat that evaluation.

The New-Hire Onboarding Register is now the primary practical office-worker scenario. Synthetic fixtures and teaching materials are already on disk. This is one consolidated request for the supervised live demonstration.

## What is already built

- Teaching inbox: six readable synthetic messages, including a complete salaried hire, an hourly hire, an unrelated note, an incomplete hire, a duplicate, and a compensation correction
- Evaluation inbox: six new messages held back for the fresh-session reuse turn
- Excel-compatible workbook with the standardized employee and compensation columns, header row only
- Human-led teaching script
- Skill draft for review
- Independent verifier and expected-row files

The workbook lives in a non-synced local directory under `../localpilot-upstream/openclaw-explore/`. Documents and Desktop remain File Provider locations and are not used.

## Demonstration capture finding

Human demonstration capture is not supported on the current Molty surface.

- Skill Workshop stores Markdown skills from conversation, `/learn`, or background review. It does not ingest mouse and keyboard traces.
- `skill-creator` authors and validates `SKILL.md` from written instructions.
- Cua `start_recording` records driver action-tool calls. Current policy denies `start_recording` and `replay_trajectory`. Recording is unavailable through MCP.
- The earlier demonstration-learning survey already found that human GUI demonstration to learned skill is missing.

The initial reusable procedure therefore has to be constructed from guided written instructions. Your live demonstration supplies the workflow. The current draft is `skill-draft/onboarding-register/SKILL.md`. It is not persisted.

## Consolidated approval requested

Approve only the named actions below. Restore temporary config, manifest, browser, and process changes afterward. Keep the saved workbook and evidence.

### A. Temporary Numbers scope

1. Add Numbers (`com.apple.Numbers`) to the temporary desktop apps list and capability manifest.
2. Keep Calculator and TextEdit. Do not add Mail, Pages, Preview, or unrestricted desktop access.
3. Keep `launch_app`, `invoke_menu`, `start_recording`, `replay_trajectory`, `get_desktop_state`, and `kill_app` denied.
4. You launch Numbers and open `/Users/tom/localpilot-upstream/openclaw-explore/onboarding-register/workbook/New-Hire-Onboarding-Register.xlsx`.
5. Save only back to that local path. Do not save into Documents, Desktop, or the Numbers iCloud folder.
6. Restart the bounded Cua daemon only as needed to load the temporary Numbers manifest, then restore the standing Calculator/TextEdit manifest afterward.

### B. Human-led teaching demonstration

1. You perform the teaching workflow with application observation, mouse, and keyboard, following `teaching/human-demonstration-script.md`.
2. Use only the teaching inbox. Leave the evaluation inbox closed.
3. Observe Numbers through the existing desktop adapter, screenshot-free, unless a later sentence in this approval is expanded to screenshots.
4. Do not capture a Cua recording. Policy keeps recording denied.
5. After teaching, independently verify the workbook against `verification/expected-after-teaching.json`.

### C. Browser access for the synthetic inbox

1. Serve only the disposable inbox from `serve_inbox.py` on loopback.
2. Use the managed `openclaw` browser profile. Do not attach the personal Chrome session, which is currently running, and do not install the Chrome extension.
3. If Molty later needs agent `browser`, expose it only for this demonstration, with the earlier isolation boundary: `dangerouslyAllowPrivateNetwork` false, `allowedHostnames` limited to `127.0.0.1`, `localhost` still blocked, and managed Chrome denied outbound TCP to Gateway `18792` and Ollama `11434`, plus a dummy unrelated local port.
4. Do not open Mail, Yahoo, or any personal mailbox.
5. Stop the inbox server and managed browser afterward.

### D. Skill persistence after your review

1. After the teaching demonstration, you review the written onboarding procedure.
2. If you accept it, persist it with Skill Workshop `draft` or `create` as `onboarding-register`. Keep autonomous mode at `propose`.
3. Do not let a background review invent a different skill.
4. Confirm the skill is listed before any reuse turn.
5. After the demonstration, archive `onboarding-register` unless you separately ask to keep it. Leave `invoice-processing` in place.

### E. Fresh-session reuse evaluation

1. Create a fresh Molty session after the skill is persisted.
2. Ask Molty to retrieve `onboarding-register` and process only the evaluation inbox.
3. Molty must update the workbook through the approved Numbers GUI. Direct `write`/`edit` of the xlsx, CSV, or sheet XML is not an acceptable completion path.
4. Temporary agent `write`/`edit` stay withheld for this workbook.
5. Independently verify employee records, salary and hourly values, duplicate handling, correction handling, missing-field blanks, and workbook persistence on disk.
6. One resident model only: standing `qwen3:4b-instruct`. No additional model loads.

### F. Temporary application permissions

1. No new macOS Accessibility, Screen Recording, or Event Posting grant.
2. Temporary desktop observe/act for Numbers only, while a desktop lease is active.
3. Temporary browser access only as named in C.
4. No unattended scheduling, cron, or unattended operation.

## Explicitly not requested

- Personal email or real employee information
- Unrestricted desktop access
- OpenClaw.app launch
- Peekaboo, screenshots, or recording
- `llama3.1:8b`, `qwen3:4b`, or `qwen3-vl:2b` loads
- Model downloads or skill-dependency installs
- LocalPilot controller changes
- Calculator retries
- Another invoice or browser-form evaluation

## Restore baseline to preserve

Standing hashes before any approved live step:

- config `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`
- adapter `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`
- policy `e65fd8ca911523b045e1f34fe6cddaf8852bbf200d581cb56099d944048f85e4`
- manifest `83bcf401f2043d55cd21825df839e55f7fae29111ac2623e6aed99ae0120f126`
- apps `8853f4d07600233989a52488092dd9c27c5a589a87a551a4b3bf27e2a24a5ca5`
- controller `a21d90e42113e509265172211dd3d4be91ada8a9316f28a8e9a118da736b8a87`

Reply with approval or changes to A–F. Live GUI teaching will not start until that approval.
