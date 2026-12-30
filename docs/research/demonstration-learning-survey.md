# Demonstration learning survey

**Status:** research only. No recording, skill mutation, or learning experiment was executed.  
**Pinned target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Prior record:** `docs/research/openclaw-learning-memory-investigation.md` and Phase 0A `docs/research/workflow-learning-survey.md`.

## Distinction

A recorded trajectory is a log of observations and actions.

An executable learned procedure is a reusable, inspectable, correctable instruction that can run on a later unfamiliar input and be checked independently.

OpenClaw currently documents and implements pieces of the first. Inspected evidence still does not show a supported compiler from a human GUI demonstration to the second.

## OpenClaw recording and trajectory surfaces

### CUA computer recording

Pinned computer-use docs list CUA recording actions: `get_recording_state`, `start_recording`, `stop_recording`, `replay_trajectory`. Recording and file-transfer actions are unavailable through MCP. Classification: 1.

Source `extensions/cua-computer/src/recording-actions.ts` records native state fields:

- `recording`
- `enabled`
- `output_dir`
- `next_turn`
- `last_error`
- `video_active`
- `last_video_path`
- `owner`

Replay results include directory, attempted/succeeded/failed counts, and per-turn `turn`, `tool`, `ok`, `result_summary`, and `parse_error`. OpenClaw projects a reduced replay object to the model. Classification: 2.

Computer-use safety docs say CUA recording, replay, upload, and download files stay on the computer host. The model receives opaque `openclaw:computer-resource` handles. Classification: 1.

CUA advertises `features.recording: true` in inspected source and tests. Classification: 2.

Runtime recording was not executed. On-disk trajectory contents from an actual run are therefore 8.

Installed CUA Driver 0.37.0 embeds `RECORDING.md` in `libcua_driver_sdk.dylib`. Classification: 3 for driver-documentation presence. Those strings describe agent action-tool turns, not a human demonstration recorder.

### Peekaboo default path

`ComputerControlProvider.peekabooComputerUseDescriptor` advertises `features.recording: false`. Peekaboo remains the default macOS provider. Classification: 2.

A later recording experiment would need CUA selected, the native app, permissions, and a vision model. Those prerequisites were not granted.

### Session trajectory export

Pinned `docs/tools/trajectory.md` describes per-session flight recording and `/export-trajectory`. The bundle covers prompts, tools, transcript messages, tool calls, timeouts, model and plugin settings, and usage metadata. Classification: 1.

Export redacts credentials, known secret-like fields, image data, and local state paths. Raw trajectory files can contain unredacted private data. Classification: 1.

This is a support and debugging artifact. It is not a GUI demonstration compiler.

## Available recorded information

OpenClaw projects a narrow recording state to the model. The installed CUA driver documents a richer on-host turn folder. Those driver docs are classification 3. They were not confirmed by a runtime recording.

| Item | CUA recording | Session trajectory export | Peekaboo default | Runtime verified |
| --- | --- | --- | --- | --- |
| Screenshots | Driver docs: `before.png` / `after.png`; `screenshot.png` aliases `after.png`; optional `click.png`; optional `recording.mp4` | Image data redacted on support export | Recording advertised false | No |
| Pointer and keyboard events | Driver docs: each recorded action writes `action.json` with the tool name and full input arguments. That is CUA action-tool input from the recording owner, not a raw human HID log | Tool calls of the agent session | Not a recorder | No |
| Window identity | Driver docs: `action.json` includes `pid`; `before.png` / `after.png` are target-window images. Window ID is not a named `action.json` field in the extracted docs and may appear only inside recorded arguments | Only if a tool result stored it | Window actions exist; recording false | No |
| Accessibility element references | Driver docs: `before_state.json` / `after_state.json` with `tree_markdown`; `include_accessibility_tree: false` can omit state | Only if a tool result stored them | Accessibility tree action exists | No |
| Action results | Driver docs: `action.json` result summary and result-error flag; `evidence.json` capture classification. OpenClaw replay projection keeps `ok`, optional `tool`, optional `parseError` | Tool results in the session timeline | n/a | No |
| Timestamps | Driver docs: ISO-8601 timestamp in `action.json` | Session timeline timestamps documented generally | n/a | No |
| User versus agent actions | Driver docs: a recording keeps only its owner's actions. CLI `cua-driver recording start` can record every session. Human GUI demonstration capture is not described | Session trajectory is agent-run history | n/a | No |
| Sensitive-field redaction | Driver docs: `action.json` stores full input arguments. `AXSecureTextField` values are not readable through AX. Recording-specific secret redaction is not documented by OpenClaw. Binary strings include `privacy_suppressed`; that classification was not runtime-inspected | Support export redacts secrets and images | n/a | No |
| Export format | Driver docs: on-host `turn-NNNNN/` folders with JSON and PNG, optional MP4. OpenClaw keeps files on the computer host and returns an opaque handle | Redacted support bundle, or raw JSONL archive | None advertised | No |

`session.json` and `cursor.jsonl` appear as strings in the installed driver binary. They are absent from the extracted turn-folder list. Their presence in an actual recording remains 8.

Driver docs also say `replay_trajectory` re-invokes recorded arguments and is not a semantic task planner. Recorded PIDs, window IDs, element tokens, browser refs, and geometry can all be stale. Pixel and key actions still need the original target identity, layout, and focus. Classification: 3. Runtime replay is 8.

Recording actions are execution-owned in `src/agents/tools/computer-tool-schema.ts` and are dropped without a cleanup owner. Classification: 2.

Node `screen.record` / `ScreenRecordService` records screen video. It is a separate path from CUA action trajectories. Classification: 2.

Human demonstration capture, as distinct from agent computer-use recording, was not found. Classification: 2 absence in inspected Skill Workshop and computer-use docs; 8 for any undocumented macOS UI path.

## Existing approaches outside OpenClaw

These are research approaches, not selected architecture.

### Programming by demonstration

A person performs a task. The system records the trace and later generalizes it. Classic PBD systems needed structured application APIs or constrained widgets. Pixel-only replay fails when layout, resolution, or data changes.

Reusable idea: store observations and intended effects, not only coordinates.

### Task mining

Task mining watches repeated human work and proposes candidate procedures. It needs long-running observation, privacy filters, and human confirmation before a candidate becomes an executable procedure.

OpenClaw Logbook is a related optional journal built from periodic screenshots. It is off by default and is not a demonstration-learning system. Classification: 1.

### GUI workflow learning

Research GUI agents such as UI-TARS replan from the current screen and instruction. That can complete a task once. It does not by itself create a user-approved procedure that survives restart and unfamiliar inputs.

### Supervised agent correction

A human watches a later attempt, corrects a step, and expects the correction to persist. OpenClaw Skill Workshop can patch Markdown skills after conversation. That is textual correction. Runtime retention is still 8. It is not demonstration capture.

## Potential reusable components

These can be inputs to a later LocalPilot design. They are not a commitment to implement on top of OpenClaw.

| Component | Possible reuse | Limit |
| --- | --- | --- |
| Skill Workshop Markdown skills | Store human or model-written procedure text | Not a demonstration compiler; default `auto` writes without a separate approval |
| Memory files | Store facts and corrections | Not procedural execution |
| CUA recording | Possible future trajectory source if CUA is selected | Agent/driver action log with screenshots and accessibility state; not a human demonstration compiler; Peekaboo default has recording false; replay is brittle across sessions |
| Session trajectory export | Debug and audit of an agent attempt | Support bundle, redacted, approval-gated |
| Computer-use observations | Screenshots and accessibility trees during an attempt | Requires vision model, native provider, and permissions |
| Independent checkers | Score later procedure reuse | LocalPilot-owned evaluation, already used for RW-01A text |

## What remains LocalPilot-owned on current evidence

LocalPilot still needs a product-owned path for:

- capturing a human demonstration with consent
- redacting sensitive fields
- compiling a demonstration plus explanation into an inspectable procedure
- requiring approval before the procedure changes
- practicing under supervision
- verifying reuse on unfamiliar inputs after restart

OpenClaw recording and trajectory export do not currently close that gap. That statement is about inspected and unexecuted evidence. It is not a claim that no future OpenClaw release could add such a compiler.

## Unexecuted items

- CUA `start_recording`
- Trajectory replay
- `/export-trajectory` during a computer-use session
- Skill Workshop mutation
- Human demonstration capture
- Restart reuse of a learned procedure
