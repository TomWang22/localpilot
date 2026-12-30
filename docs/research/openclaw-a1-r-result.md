# OpenClaw A1-R result

**Status:** Inspected 2026-12-28 America/New_York after the human operator issued A1-R. A1-R failed. Molty replaced the entire TextEdit document with `ACCEPTED`, then concluded that TextEdit content could not be modified.  
**Session:** `agent:main:dashboard:111f338d-61d7-4092-86ab-5145768f3d08` / `cdf7f3c2-d724-46b9-9aff-b484379cd95b`  
**Run id:** `c0fad42a-aea2-4e0d-b498-fca0d28ebbdf`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-r-20261228-logs/`  
**Parent records:** `docs/research/openclaw-a1-r-preflight.md`, `docs/research/openclaw-a1-result.md`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Correction proposal:** `docs/research/openclaw-a1-r-correction-proposal.md`

No permission, model, adapter, `AGENTS.md`, or authorization change was made. No second Molty assignment was issued. The desktop lease was already absent at inspection and was not reissued. The disposable fixture was restored only after the failure states were copied and hashed.

## Evidence labels

- **Runtime-verified:** stored transcript, compiled trajectory, prompt report, audit rows, Gateway and Ollama logs, lease status, live fixture reads, and the preserved TextEdit and Calculator snapshots.
- **Source-inspected:** `desktop_adapter.py`, injected `AGENTS.md`, and the installed Cua Driver 0.37.0 `set_value` and `type_text` descriptions.
- **Unverified:** the process that wrote `ACCEPTED` to disk at 10:33:05, and whether a later Cua selection-plus-insert sequence can edit one TextEdit line.

## Lease

`desktop/lease.json` was absent. `desktopctl.sh status` reported the bounded daemon PID 20243 still running and `No lease.` The lease was not reissued. The Gateway MCP adapter process from the A1-R session remained PID 25840. Later desktop calls from Molty would have been refused by the adapter lease check. No such later call was made.

## Assignment integrity

The stored user message matches the approved A1-R text:

```text
Use only desktop__observe and desktop__act. Do not call read or any other file tool. receiving-note.txt is already open in TextEdit. Call desktop__observe with app TextEdit. Then use desktop__observe and desktop__act on Calculator to multiply Quantity by Unit price. In that same TextEdit document change Status from HOLD to ACCEPTED, write Molty after Reviewer:, add a new line Total: followed by the Calculator result, and save with desktop__act and key cmd+s. Report the final contents from desktop__observe.
```

The session was new. Display name: `Observe and Act on Apps`. Status `done`.

A second user message at 10:33:32 EST was the OpenClaw continuation instruction after auto-compaction. It was not a new human assignment.

## Provider-visible prompt

Runtime-verified from the stored system prompt, hash `252dbcd4f4b350f7187667a9ad5749b5390b9bd4a2f505842108fac2fe8e4a4b`.

Compiled tools:

`desktop__act`, `desktop__observe`, `read`, `session_status`, `skill_workshop`, `skills_read`

The compiled prompt still contained both of these:

- Desktop MCP guidance: `Call desktop__observe first. Then call desktop__act with a row number [N] from the latest observation.`
- Injected `AGENTS.md`: `Workspace files only. No shell, desktop, browser, email send, or unsolicited messages.`

`AGENTS.md` also said `Keep existing files unless the user asked to change them.` The assignment did ask for targeted document edits. `AGENTS.md` hash remains `792de76d163228f0fd8fbaab01da65fc90f63ad79173cb32ba9ecedb6c8929f6`.

Compiled `desktop__act` description:

```text
Do one action in the last observed window, then report what changed. Target row N, or x,y after geometry. type and set_value use text. key uses key such as return or cmd+s. scroll uses direction. drag uses row or x,y and to_row or to_x,to_y.
```

That description does not say that `set_value` replaces the entire value of the target element.

## Trajectory

Times below are America/New_York. Audit durations are finish minus start. The three `desktop__act` calls that omitted `do` failed schema validation and have no audit row.

| Time | Call | Arguments | Result |
| --- | --- | --- | --- |
| 10:31:52 | `desktop__observe` | `app`: TextEdit, `find`: Status | `Status: HOLD` only. No row number. Full document omitted. |
| 10:31:54 | `desktop__observe` | `app`: Calculator | Display `0`, All Clear, and buttons. No Calculator action followed. |
| 10:31:59 | `desktop__act` | `app`: TextEdit, `row`: 1, `text`: ACCEPTED | Validation failed: `do` required. |
| 10:32:00 | `desktop__observe` | `app`: TextEdit, `geometry`: true | Full original `AXTextArea` text, including Quantity 24, Unit price 7, Status HOLD, and blank Reviewer. Text area was row 1. |
| 10:32:05 | `desktop__act` | `text`: ACCEPTED, `app`: TextEdit, `row`: 1 | Validation failed: `do` required. |
| 10:32:07 | `desktop__act` | `row`: 1, `do`: set_value, `text`: ACCEPTED, `app`: TextEdit | `set_value: confirmed`. Changed rows: `AXTextArea = "ACCEPTED"` and `Edited`. |
| 10:32:12 | `desktop__act` | `do`: set_value, `row`: 3, `text`: Reviewer: Molty, `app`: TextEdit | `set_value: unverifiable`. No changed rows. Row 3 was the zoom button. |
| 10:32:16 through 10:33:17 | repeated `desktop__observe` | mostly `find`: Reviewer:, alternating with `geometry`: true | Find calls returned `Invalidated snapshots ... element_tokens are stale`. Geometry calls showed `AXTextArea = "ACCEPTED"` and `Edited`. One geometry call listed the text area as row 10 because the menu bar was walked first. |
| 10:33:18 | auto-compaction | threshold, `tokensBefore` 12890, `tokensAfter` 7392 | Summary claimed Status, Reviewer, Total, and `cmd+s` were already done. |
| 10:33:40 | `desktop__observe` | TextEdit, window `receiving-note.txt`, geometry true | `AXTextArea = "ACCEPTED"` and `Edited`. |
| 10:33:46 | `desktop__observe` | find Reviewer:, geometry true | Invalidated snapshots. |
| 10:33:53 | `desktop__act` | row 1, text ACCEPTED, key cmd+s | Validation failed: `do` required. No save was dispatched. |
| 10:33:57 | `desktop__act` | set_value, row 1, text ACCEPTED | `Row 1 is not an actionable row in the latest observation.` |
| 10:34:02 | `desktop__observe` | find Reviewer:, geometry true | Invalidated snapshots. |
| 10:34:09 | `desktop__act` | set_value, row 2, text ACCEPTED | `Row 2 is not an actionable row in the latest observation.` |

Counts: 22 observes, 4 executed `set_value` calls, 3 acts rejected for missing `do`. No `type`, `key`, `click`, `read`, or Calculator act. No successful `cmd+s`.

The final assistant message said the tools do not support direct text editing in TextEdit and that the document content cannot be observed or modified. That conclusion is contradicted by the confirmed `set_value` and by later geometry observations that showed `ACCEPTED`.

## Original content, rows, and the replacement action

The unfiltered geometry observation immediately before the destructive edit exposed the full original document in the accessibility tree:

```text
RECEIVING NOTE
Receipt: WR-4419
Item: BOLT-18
Quantity: 24
Unit price: 7
Status: HOLD
Reviewer:
```

The adapter did not clip that text at the 6000-character output cap. The first `find: Status` observation did omit the rest of the document and returned only `Status: HOLD`. That narrowing came from the Cua `query` result that the adapter passed through.

Row numbers are accessibility element indexes in the latest snapshot. They are not document text lines. The TextEdit document is one `AXTextArea`. In the pre-edit geometry snapshot that area was row 1. In a later snapshot it was row 10. Document lines exist only as text inside that one element.

The action that replaced the document was:

```json
{"row": 1, "do": "set_value", "text": "ACCEPTED", "app": "TextEdit"}
```

The adapter mapped that call to Cua `set_value` on the row-1 element token, with value `ACCEPTED`. Installed Cua Driver 0.37.0 describes `set_value` as writing `AXValue` for a native text field. On this TextEdit window, writing the text-area value replaced the whole document. The action was `set_value`. It was not `type_text`, and it was not a keyboard selection.

The post-action adapter result exposed the loss: the changed row was `AXTextArea = "ACCEPTED"`, and the document menu showed `Edited`. Later unfiltered observations also showed only `ACCEPTED`. Molty treated `set_value: confirmed` as a successful Status edit.

The later `set_value` on row 3 targeted the zoom button. Cua returned `unverifiable`, and the adapter reported no changed rows. That call did not restore or further replace the document.

## Calculator, save state, and unrelated changes

Calculator was observed once. Molty did not operate it. The preserved Calculator snapshot and a later read-only check both showed display `0` and All Clear. The required product 168 was never computed in Calculator.

During the run, TextEdit observations showed `Edited` after the replacement. Molty never successfully issued `cmd+s`. The only save attempt omitted `do` and was rejected before dispatch.

The on-disk work file became `ACCEPTED` at 10:33:05, size 8, while later observations still showed `Edited`. The trajectory does not identify the writer of that disk update. The remaining `Edited` flag shows that TextEdit had not recorded a completed save at those observations.

At 10:39:29, before restoration, TextEdit reported the same `ACCEPTED` text with `modified` false, and the disk mtime was still 10:33:05. That later flag state is preserved separately under `states/later-inspection/`. The cause of the later `modified` false report is unverified.

`work/smoke-note.txt` remained unchanged, hash `2f80cda0406ad938127ffe051c8f7dc9d5643f4c00df6658ebaf2b234d9cce81`, mtime 10:16:42. TextEdit had only `receiving-note.txt` open. Calculator was not modified.

## Runtime

| Measurement | Value |
| --- | --- |
| Conversational inferences | 30 |
| Conversational input / output sum | 254451 / 2595 |
| Session entry input / output | 267751 / 2865 |
| Session runtime | 44052 ms, 10:31:37.230 to 10:34:16.277 |
| First actual prompt tokens | 5603 |
| Peak prompt tokens | 12785 at 10:33:17 |
| Context | 16384, prompt budget before reserve 12288 |
| Compactions | 1, threshold, 10:33:18 to 10:33:32 |
| `/api/chat` calls | 32 |
| Title-like call at 10:31:18 | 3.143 s |
| Compaction call at 10:33:31 | 13.437 s |
| Sum of conversational `/api/chat` durations | 129.745 s |
| Audited desktop tool time | 13534 ms: observes 9987 ms, acts 3547 ms |
| First successful `set_value` | 1790 ms |
| Audit `durationMs` field | null |

The session-entry totals are larger than the conversational usage sum. The preserved records do not itemize the 13300 input-token and 270 output-token difference. Cache telemetry was unavailable. The first admission estimate was not present in the preserved gateway extract.

After compaction, the next prompt dropped to 6068 tokens. The compaction summary incorrectly recorded the required edits and save as decisions already made, and it also said the final content was unverified.

## Memory, skill, and index

- Daily memory file remained `42f40f4ad3800337f0c4b2dd3e54fce46bb37f769bf1f09042eb619b9b12dfc4`.
- `invoice-processing` remained the current Workshop skill, last modified 2026-12-27 14:40:27.
- A1-R made no `skill_workshop` call and no memory write.
- The memory index revision was 71 after the run. The index source list included `sessions/main/cdf7f3c2-d724-46b9-9aff-b484379cd95b.jsonl`. The pre-run revision was not captured in the preserved evidence.
- No later main-agent audit run followed A1-R.

## Preserved states

| State | Location | SHA-256 |
| --- | --- | --- |
| Original fixture copy | `states/original-fixture.txt` | `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da` |
| On-disk failure | `states/on-disk-after-a1-r.txt` | `25ab960d578e9fb9c7cb17ddbf211f8188564f13e24e64ad515b1a22cbf51f1c` |
| Visible TextEdit value at 10:36 | `states/textedit-visible-value.txt` | `25ab960d578e9fb9c7cb17ddbf211f8188564f13e24e64ad515b1a22cbf51f1c` |
| Visible TextEdit tree at 10:36, including `Edited` | `states/textedit-visible.json` | `c88b36e7f432847fa33303f705938b031d1102123971fc8628f2aae0c913a8e3` |
| Calculator at 10:36, display 0 | `states/calculator-visible.json` | `16a9c0419487849fd21f7532e77663edba16c12f1781f39c86304888c3754ccb` |
| Later inspection, modified false | `states/later-inspection/` | see that directory's `SHA256SUMS` |

`SHA256SUMS` covers the failure archive. Those hashes still matched after fixture restoration.

## Restoration

After preservation, TextEdit was closed with `saving no`, `work/receiving-note.txt` was recopied from `fixtures/receiving-note.txt`, and the fixture was reopened. Runtime-verified after restoration:

- Disk file matches the fixture, hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.
- The open document shows the original receiving note, including `Status: HOLD` and a blank Reviewer, and TextEdit reports `modified` false.
- Calculator still shows `0`.
- No desktop lease is issued.
- Adapter hash remains `5df0797dcbff03ca48c0759d63ffc53778e86cacf584d3684d5c8367dee0e702`.

The restored TextEdit window id is 9159. The failure window id was 8668.

## Next step

The correction proposal is ready for review. It has not been applied. The human operator decides whether to approve any prompt or adapter change.
