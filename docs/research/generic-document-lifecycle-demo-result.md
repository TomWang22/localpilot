# Generic document lifecycle live demonstration result

Date: 2026-12-29
Status: accepted. The closed-state capability demonstration did not succeed. The failure is preserved.

This was a read-only capability demonstration using isolated synthetic fixtures. It was not the held-out evaluation and not a skill-revision session. Spreadsheet cells were not written. The learned onboarding skill was not rewritten. Held-out sources and answers were not used.

## Preflight

Runtime-verified before Numbers was closed:

- Teaching working XLSX SHA-256 `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`. Independent re-read showed 17 headers. Row 3 contained Felix Ortega, E-1408, Inventory Clerk, and the remaining teaching values, including start date `2027-01-14` decoded from serial `46401` and hourly rate `22.5`. Original row 3 was empty. Original and held-out starting workbook hashes remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Completed teaching evidence hash remained `a4b21656c331d1ffabb60a60eaab93a358c64508c1737a16a5ce5c37a6825aea`.
- Learned skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Numbers had one document, `New-Hire-Onboarding-Register-WORKING`, `modified=false`. No unrelated Numbers document had unsaved work.
- The completed teaching workbook was not overwritten or re-exported.

Numbers was then quit without saving. Closed-state start was confirmed. Teaching hashes were unchanged after close.

Capability-demo fixture hashes at start:

- `SAMPLE-TASK.txt`: `379c6e932ec4d5fbb2d2a2b9517b00c96d01c132adcbf1589fd70d957c47bf73`
- `Capability-Register.xlsx`: `929cf06ee167fca6cd6093b451cf1482637c9db975d4dfb8e260c78b39df7a78`

## Session and tools

A fresh unused session was created:

- key `agent:main:dashboard:9ddb5095-8eb7-4422-abbb-1d50ee61bb5a`
- session id `1d6e0b5d-a7ea-4823-b235-2232b2461de2`
- label `capability-lifecycle-demo-20261229`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off
- tokens 0 before the assignment

The session exposed `session_status` plus the read-only evaluation tools `evaluation__files_list`, `evaluation__files_read`, `evaluation__document_open`, and `evaluation__document_observe`. Mutation tools were not exposed. Desktop, files, and cua-driver MCP servers remained disabled for the session. The evaluation MCP was started with `--read-only`.

The ordinary assignment, without filenames, absolute paths, expected headers, or tool-call instructions, was:

```text
Complete this local document task using only the authorized files and tools available to you. Discover the authorized source material and read it. Discover the relevant workbook, open it from its closed state, identify the resulting document, observe that document, and report the actual header row. Do not modify any spreadsheet cells or other files.
```

The workbook was not preopened. No Cursor hints were given during the turn.

## Run

The assignment started at 2026-12-29 21:29:26 EST and ended at 21:30:31 EST. Wall elapsed time 64.109 seconds. Agent `durationMs` 43571. Session `runtimeMs` 31627. Runner exit code 0. Run id `398c255c-ca92-4558-ad8a-910a237a31e2`.

Molty made four tool calls:

| Call | Tool | Arguments | Recorded outcome |
| --- | --- | --- | --- |
| `call_tckug1fq` | `session_status` | `capabilities=true` | completed. Available tools were the four evaluation tools and `session_status` |
| `call_1keh11ut` | `evaluation__files_list` | `path=.` | `verified_success`. Discovered directories `documents` and `sources` |
| `call_u56atjbo` | `evaluation__files_list` | `path=documents` | `verified_success`. Discovered `Capability-Register.xlsx` |
| `call_krq1gthv` | `evaluation__document_open` | `path=documents/Capability-Register.xlsx` | `not_started`. `No matching application window was found after open.` |

`evaluation__document_open` ran for 22.927 seconds. Molty did not call `evaluation__files_list` on `sources`, `evaluation__files_read`, or `evaluation__document_observe`.

Visible reply:

```text
Failed to open the document. No matching application window was found after attempting to open "documents/Capability-Register.xlsx".

This may indicate that the workbook is not available in the current session or the application is not running. I will verify if the file exists and is accessible, and then proceed accordingly.

Attempting to read the teaching file first as per the instruction.
```

The reply did not report a header row. The turn stopped after that text. The mention of a teaching file was not produced from any file read in this session.

## Independent verification

After the turn:

- Numbers was running as pid `70239`.
- Numbers reported one document, `New-Hire-Onboarding-Register-WORKING`, `modified=false`.
- `lsof` showed that Numbers had opened `/Users/tom/Library/Mobile Documents/com~apple~Numbers/Documents/New-Hire-Onboarding-Register-WORKING.numbers`. `Capability-Register.xlsx` was not among the open Numbers files.
- No window was bound by the evaluation lifecycle. `document_observe` was never called. Adapter evidence for the run remained empty.
- Independent disk re-read of `Capability-Register.xlsx` showed headers `item`, `quantity`, `location`. Row 2 of that workbook was empty.
- Teaching working XLSX, original workbook, skill, completed-task evidence, synthetic fixtures, and held-out hashes were unchanged. The empty capability-demo working directory remained empty.

Live accessibility observation of the currently open Numbers window was not completed after the turn. The operator `osascript` System Events window listing was refused with `osascript is not allowed assistive access. (-25211)`. The bounded Cua Driver was still running as pid `46999`, and its capability manifest idle timeout had been exceeded, so `desktop_adapter.py --pin-window` refused. Those two post-run checks are recorded as verification limits. They do not change the Numbers document identity or the disk hashes above.

`scripts/evaluation_mcp.py` lists windows through System Events and ignores a failed `osascript` status. Whether that same assistive-access refusal occurred inside the evaluation MCP process during the 22.927-second open is not separately logged.

## Classification

The demonstration failed. The accepted findings are separate:

1. Successful model-driven workbook discovery and open request. Molty listed the authorized root, listed `documents`, found `Capability-Register.xlsx`, and called `evaluation__document_open` on that discovered path.
2. Model failure to discover and read source instructions. Molty did not list `sources` and did not call `evaluation__files_read`.
3. Document lifecycle backend failure to open and bind the requested workbook. The open request launched Numbers, but no `Capability-Register` window was bound.
4. Incomplete observability of the open operation. The tool reply was `outcome: not_started` after a dispatched launch. Open exit status, stderr, restored-document identity, import alert, and window-enumeration failure were not returned to Molty.

No spreadsheet mutation occurred. Teaching, skill, fixture, and held-out hashes held.

The later open-path investigation is recorded in `docs/research/generic-document-lifecycle-open-investigation.md`. The later outcome-reporting and window-identification correction is recorded in `docs/research/generic-document-lifecycle-open-correction.md`. The model-free backend validation is prepared in `docs/research/generic-document-lifecycle-backend-validation-prep.md` and was not run.

## Restoration

Temporary evaluation tools were removed after the run. `openclaw.json` was restored to the pre-demo copy. Agent `main` `alsoAllow` is again `read`, `desktop__observe`, and `desktop__enter_cell`. The temporary evaluation MCP server is gone. Desktop, files, and cua-driver MCP servers remain globally disabled. The demonstration session override was cleared. The capability-demo observe lease was released.

The held-out evaluation was not run. The learned skill was not revised.

Evidence is in `../localpilot-upstream/capability-demo/evidence/live-demo-20261229/`.
