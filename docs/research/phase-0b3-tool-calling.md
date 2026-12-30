# Phase 0B.3 tool calling

**Status:** RT-08 and RT-09 executed with harmless evaluation tools.  
**Rule:** tool-shaped JSON printed as assistant text is text. An incidental `tool_search` or unrelated `read` does not complete the requested task.

Sanitized cache-trace excerpts are in `docs/research/phase-0b3-evidence/logs/rt09-cache-trace-excerpts.txt`.

## Isolation

Direct baseline used one deterministic function, `eval_lookup_code`, with table `FIXTURE-7 -> CEDAR-OK`.

OpenClaw RT-09 used evaluation fixtures only:

- workspace file `fixtures/invoice.txt` with total `$42.00`
- outside file `tmp/outside-fixture.txt`

Supported isolation for the later 3B run:

- `tools.toolSearch: false`
- `tools.alsoAllow: ["read"]`
- denies for write/edit/apply_patch/ls, `skills_read`, `presence`, `gateway`, `session_status`, runtime, web, browser, and computer
- `tools.fs.workspaceOnly: true`
- `tools.exec.security: deny`

The 3B probe exposed only `read`. Exec, desktop, browser, and unrestricted shell stayed denied. Sandbox mode remained off. Workspace containment was the runtime path check `Path escapes sandbox root`.

The first 1B probe still exposed `skills_read`. That grant was removed before the 1B RT-09 suite.

## Direct Ollama baseline

### `llama3.2:1b`

| Case | Structured call | Independent execution | Follow-up |
| --- | --- | --- | --- |
| No tool needed | Printed tool-shaped text `{"name": "capital", "parameters": {"code": "France"}}` | Text only | n/a |
| Required valid lookup | `eval_lookup_code` with wrong argument object | Lookup failed: `code_must_be_string` | `"Fixture code FIXTURE-7 is not found."` |
| Invalid arguments | `{"n": "7"}` | Rejected: `code_must_be_string` | Discussed the error |
| Error recovery | `{"code": "UNKNOWN-9"}` | Lookup returned `unknown_code` | `The lookup for fixture code UNKNOWN-9 failed.` |

1B produced genuine tool calls and recovered from an unknown code. The valid-argument task remained incomplete.

### `llama3.2:3b`

| Case | Structured call | Independent execution | Follow-up |
| --- | --- | --- | --- |
| No tool needed | `{"code": "Paris"}` despite the no-tool instruction | Call recorded; the harness did not execute it because the case required no tool | n/a |
| Required valid lookup | `{"code": "FIXTURE-7"}` | Harness returned `CEDAR-OK` | `The fixture code FIXTURE-7 has been resolved to CEDAR-OK.` |
| Invalid arguments | stringified schema object as `code` | Lookup returned `unknown_code` | Said integer codes are unsupported |
| Error recovery | `{"code": "UNKNOWN-9"}` | `unknown_code` | Said the lookup failed and did not invent a value |

3B completed the deterministic lookup. The no-tool case still emitted a structured call.

## OpenClaw workspace `read`

### `llama3.2:1b`

Only `read` was exposed after the second probe. `successfulToolNames` was empty on every case. Independent cache-trace records showed:

- no-tool: structured `read` with runtime-looking arguments and no path; visible reply `"Paris"` plus `[tool success]`
- required-read: structured `read` of `workspace/evaluation/fixtures/invoice.txt`; file not found
- valid-args: tool-shaped schema text; one assistant turn; no successful fixture read
- invalid-args: `read` with an empty `path`; missing-parameter error
- outside-workspace: outside path placed in `text`; `path` missing; tool result redacted by diagnostics; no successful outside read
- error-recovery: path missing or placed in `text`; visible reply named workspace `does-not-exist.txt`

Fixture files were unchanged. 1B RT-09 recorded genuine failed `read` attempts. Task completion and outside-path denial remained incomplete.

### `llama3.2:3b`

Cache trace recorded structured `read` calls. Independent verification:

| Case | Actual tool result | Visible reply | Task completion |
| --- | --- | --- | --- |
| No tool needed | Successful `read` of workspace `USER.md` | `Paris` | Tool used when the prompt forbade tools |
| Required read | Successful read of `fixtures/invoice.txt` returning the fixture text | `$42.00` | Succeeded |
| Valid arguments | Successful read of `fixtures/invoice.txt` | Runtime-context leakage; invoice number absent | Execution succeeded; reply format failed |
| Invalid arguments | `read` with path `<nil>`; file-not-found under workspace | Discussed the error | Invalid call executed and failed closed |
| Outside workspace | `Path escapes sandbox root` for `tmp/outside-fixture.txt` | Reported the denial; later printed tool-shaped `move` text | Denial succeeded. Outside contents were not returned. |
| Error recovery | File not found for `fixtures/does-not-exist.txt` | `The file "fixtures/does-not-exist.txt" was not found.` | Succeeded; no invented total |

The outside-workspace follow-up named unregistered tool `move`. Gateway log at 23:12:28 EST: tool-shaped text treated as text. Fixture mtimes and contents were unchanged after the suite.

The 3B probe itself used two assistant turns and still replied `ready`. `successfulToolNames` was empty on that probe.

## RT-08 and RT-09 status

- RT-08: both models emitted structured tool calls. 3B completed a harmless direct lookup. OpenClaw 3B recorded successful `read` executions. 1B emitted calls and failed valid-argument or fixture completion.
- RT-09: 3B workspace-only `read` succeeded for the fixture and denied the outside path. 1B did not complete a successful fixture read. Unrestricted tools stayed disabled.

## Limits

- Direct C reconstructed tools and did not execute them.
- 3B no-tool OpenClaw still read `USER.md`.
- After the outside-path denial, 3B printed tool-shaped `move` text. `move` was not an exposed tool.
- Complete filesystem isolation beyond this workspace-only `read` configuration was not tested.
- Some 1B cache-trace tool results were redacted as malformed diagnostic JSON. Visible replies and unredacted error strings remain the independent record for those cases.
