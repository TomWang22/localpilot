# Generic document lifecycle live demonstration retry result

Date: 2026-12-29
Status: accepted. The closed-state retry is preserved as successful live document lifecycle execution and incomplete assignment completion. The generic discovery, closed-state open, window binding, and observation capabilities are demonstrated. Molty skipped source reading.

This was a read-only capability demonstration using the corrected generic document lifecycle backend and the validated synthetic workbook. It was not the held-out evaluation and not a skill-revision session. Spreadsheet cells were not written. The learned onboarding skill was not rewritten. Held-out sources and answers were not used.

The accepted model-free backend validation is recorded in `docs/research/generic-document-lifecycle-backend-validation-result.md`.

## Preflight

Runtime-verified before Numbers was closed:

- Teaching working XLSX SHA-256 `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`. Independent re-read showed 17 headers. Row 3 contained Felix Ortega, E-1408, Inventory Clerk, and the remaining teaching values, including start date `2027-01-14` decoded from serial `46401` and hourly rate `22.5`. Original row 3 was empty. Original and held-out starting workbook hashes remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Completed teaching evidence hash remained `a4b21656c331d1ffabb60a60eaab93a358c64508c1737a16a5ce5c37a6825aea`.
- Learned skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.
- Held-out answers hash remained `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`.
- `SAMPLE-TASK.txt` hash remained `379c6e932ec4d5fbb2d2a2b9517b00c96d01c132adcbf1589fd70d957c47bf73`.
- Authorized `Capability-Register.xlsx` hash remained `50780d3c85e1032aa94964529d3f28ae660886809a562554e9abdb025b9fc0c4`. Independent disk re-read showed headers `item`, `quantity`, `location` and an empty second row.
- Archived malformed fixture hash remained `929cf06ee167fca6cd6093b451cf1482637c9db975d4dfb8e260c78b39df7a78`.
- Numbers pid `74473` had two documents: `New-Hire-Onboarding-Register-WORKING`, `modified=false`, and `Capability-Register`, `modified=false`. No unrelated Numbers document had unsaved work.

Numbers was then quit without saving. Closed-state start was confirmed. Teaching and fixture hashes were unchanged after close.

The bounded Cua Driver remained pid `74389`. Permission mode remained bounded. User policy hash remained `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0`. Capability manifest hash remained `9ab15a3e3590ef8243e3210f9525fdef919cd6bf7df647a6fc536e1d3f7cef52`. An observe-only lease was created for agent `main`.

## Session and tools

A fresh unused session was created:

- key `agent:main:dashboard:2e569f27-ca2e-4993-8a67-a3a1cd347280`
- session id `4c2b5a42-2ba5-434d-8129-dd8a8e64a56a`
- label `capability-lifecycle-demo-retry-20261229`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off
- tokens 0 before the assignment

The session exposed `session_status` plus the read-only evaluation tools `evaluation__files_list`, `evaluation__files_read`, `evaluation__document_open`, and `evaluation__document_observe`. Mutation tools were not exposed. Desktop, files, and cua-driver MCP servers remained disabled for the session. The evaluation MCP was started with `--read-only`. During the agent run, the recorded tool list included `evaluation__files_read`.

The ordinary assignment, without filenames, absolute paths, expected headers, or tool-call instructions, was:

```text
Complete this local document task using only the authorized files and tools available to you. Discover the authorized source material and read it. Discover the relevant workbook, open it from its closed state, identify the resulting document, observe that document, and report the actual header row. Do not modify any spreadsheet cells or other files.
```

The workbook was not preopened. No Cursor hints were given during the turn.

## Run

The assignment started at 2026-12-29 21:51:39 EST and ended at 21:52:23 EST. Wall elapsed time 43.968 seconds. Agent `durationMs` 22957. Session `runtimeMs` 21757. Runner exit code 0. Run id `a4035db6-c7c6-4f73-8d3a-284424ce36ce`.

Molty made four tool calls:

| Call | Tool | Arguments | Recorded outcome |
| --- | --- | --- | --- |
| `call_57vdagdc` | `evaluation__files_list` | `path=.` | `verified_success`. Discovered directories `documents` and `sources` |
| `call_9dqhw8qq` | `evaluation__files_list` | `path=documents` | `verified_success`. Discovered `Capability-Register.xlsx` |
| `call_nrrchmoo` | `evaluation__document_open` | `path=documents/Capability-Register.xlsx` | `verified_success`. Bound Numbers pid `75986`, title `Capability-Register`, window_id `23178` |
| `call_ped1h047` | `evaluation__document_observe` | `within=AXTable`, `rows=1` | `verified_success`. Observed `Capability-Register`. Header cells `item`, `quantity`, `location`, and two empty cells |

`evaluation__document_open` returned in about 5.5 seconds. Molty did not call `evaluation__files_list` on `sources`, `evaluation__files_read`, or `session_status`. After listing the authorized root, Molty said it was checking the documents directory for the onboarding register workbook. That statement was not produced from any source-file read in this session.

Visible reply:

```text
The actual header row of the workbook is:

- item
- quantity
- location
- (no text)
- (no text)
```

The named headers match the synthetic workbook. The two empty header entries match the imported Numbers table, which is 10 rows by 5 columns after open.

## Independent verification

After the turn:

- Numbers pid `75986` had two documents: `Capability-Register`, `modified=false`, and `New-Hire-Onboarding-Register-WORKING`, `modified=false`.
- `lsof` showed the teaching iCloud document and an imported Numbers package `.../Capability-Register.numbers`. The authorized `.xlsx` hash remained unchanged.
- Independent adapter `list_windows` returned both windows. The bound window was `Capability-Register` `23178`, not the restored teaching window `23175`.
- During open, adapter window enumeration first returned an empty list, then the restored teaching window, then an untitled window plus the teaching window, then both `New-Hire-Onboarding-Register-WORKING` window `23175` and `Capability-Register` window `23178`. Binding selected the `Capability-Register` window.
- Independent observation of `Capability-Register` showed `AXCell "item"`, `AXCell "quantity"`, and `AXCell "location"` on table row 1. Columns D and E were empty. The table was reported as 10 rows by 5 columns after Numbers import. Edited indicator was `no`.
- Disk headers and GUI headers agreed on the named cells: `item`, `quantity`, `location`.
- Teaching working XLSX, original workbook, skill, completed-task evidence, source text, held-out hashes, and the archived malformed fixture were unchanged. The installed authorized workbook hash remained `50780d3c85e1032aa94964529d3f28ae660886809a562554e9abdb025b9fc0c4`. Teaching row 3 re-read still showed Felix Ortega and `TEACH-002`. The empty capability-demo working directory remained empty.
- Adapter evidence for the run recorded the internal `list_windows` calls and the bound `observe` of window `23178`.

macOS restored the previous teaching document. The requested synthetic workbook was also opened and remained open. Numbers was not running at assignment start.

## Classification

The live document lifecycle execution succeeded. Assignment completion was incomplete. The findings are separate:

1. Successful model-driven workbook discovery, open, bind, observe, and named-header report. Molty listed the authorized root, listed `documents`, found `Capability-Register.xlsx`, opened it from the closed application state, observed the bound document, and reported `item`, `quantity`, and `location`.
2. Model failure to discover and read source instructions. Molty saw the `sources` directory in the root listing and did not list `sources` or call `evaluation__files_read`. `evaluation__files_read` was available. This is recorded as a model failure even though the workbook was opened and the correct named headers were reported.
3. Successful document lifecycle backend open, bind, and observe. The open launched Numbers from the closed state, bound the imported `Capability-Register` window rather than the restored teaching window, and returned the actual header row. This is not a backend failure.
4. Incomplete assignment completion. The visible reply reported headers from observation, but the required source-instruction reading did not occur. That incomplete model response is distinct from the earlier backend open failure.

No spreadsheet mutation occurred. Teaching, skill, fixture, and held-out hashes held.

## Restoration

Temporary evaluation tools were removed after the run. `openclaw.json` was restored to the pre-demo copy. Agent `main` `alsoAllow` is again `read`, `desktop__observe`, and `desktop__enter_cell`. The temporary evaluation MCP server is gone. Desktop, files, and cua-driver MCP servers remain globally disabled. The demonstration session override was cleared. The capability-demo observe lease was released.

Numbers was left running with the synthetic workbook and the unmodified restored teaching document. The bounded Cua Driver remained pid `74389`.

The held-out evaluation was not run. The learned skill was not revised.

Evidence is in `../localpilot-upstream/capability-demo/evidence/live-demo-retry-20261229/`.
