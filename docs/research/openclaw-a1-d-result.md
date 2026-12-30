# OpenClaw A1-D result

**Status:** Inspected 2026-12-28 America/New_York. A1-D is not a clean assignment success. The visible TextEdit document and the on-disk file now contain the requested text, but Molty reported three `desktop__act` timeouts, never operated Calculator, never issued `cmd+s`, and ended without observing the final document. The timeouts were false failures: each timed-out `replace_text` continued and completed after OpenClaw had already returned `Request timed out`.  
**Session:** `agent:main:dashboard:9dd1c8f1-8b42-4eac-a6e6-b2d2f1c202c4` / `10231b0f-553f-4497-b653-e22d28a64f15`  
**Run id:** `e665b252-7386-496c-b1bc-ee6562e4f415`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-d-20261228/a1-d-run/`  
**Parent records:** `docs/research/openclaw-a1-d-preflight.md`, `docs/research/openclaw-a1-d-surface-diagnostic.md`  
**A1-D config checksum:** `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`  
**Restored config checksum:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`

Evidence was preserved before the previous Molty tool policy was restored. The TextEdit document was not manually saved during this inspection. Adapter, timeouts, model, prompts, and context size were not changed. No second assignment was issued.

## Evidence labels

- **Runtime-verified:** stored transcript, decoded trajectory, prompt report, Gateway timeout logs, Ollama `/api/chat` lines, TextEdit unified log, Calculator unified log, live fixture hash, AppleScript TextEdit read, adapter observations, window screenshots, lease status, and the restored config reload.
- **Source-inspected:** corrected adapter `replace_text`, `Driver.rpc`, `serve`, OpenClaw MCP request lifecycle, and the MCP client timeout/cancel path.
- **Unverified:** who initiated the 11:30:26 TextEdit write; whether the adapter wrote a late JSON-RPC reply after each timeout; whether a desktop lease file still existed during the A1-D run itself. The operator's original screenshot was described in the inspection request and was not found on the Desktop during this inspection. The later window capture independently shows the same visible state.

## Verified failure boundaries

1. **OpenClaw MCP request timeout at 45000 ms.** Each `desktop__act` lasted 45.010–45.023 s and returned `REQUEST_TIMEOUT` / `Request timed out`. The connection timeout of 15000 ms was not the failing boundary.
2. **Timeout during Cua Driver execution, before the adapter reply reached OpenClaw.** TextEdit selection events continued through each 45 s window. The first insert of each replacement occurred after the timeout. OpenClaw therefore never received the adapter's post-action verification.
3. **Cancellation did not stop the in-flight mutation.** Source-inspected MCP client code sends `notifications/cancelled` on timeout. Source-inspected adapter `serve()` ignores messages without an `id`. Runtime-verified TextEdit inserts continued after each timeout, including one insert after the session had already ended.
4. **OpenClaw classified the timed-out acts as failed and non-mutating.** Trajectory `lastToolError` records `executionStarted: true` and `mutatingAction: false`. Subsequent observations contradicted that classification.
5. **Molty treated the timeouts as proof that the document was unchanged.** After the third timeout it calculated `24 × 7 = 168` internally, skipped Calculator and save, and reported that the document had not been updated.
6. **Saved-state signals remain inconsistent.** The on-disk file matches the visible document text. The TextEdit window title still shows `Edited`. AppleScript reports `modified` false. The adapter reports `Document edited: yes` and `Document saved: no`.

The Cua `get_window_state` `timeout_ms` of 3000, the adapter `Driver.rpc` wait, and OpenClaw run-budget / compaction timeouts were not the failing boundaries of this run.

## Lease and restoration

At first inspection, `desktop/lease.json` was absent. `desktopctl.sh status` reported the bounded daemon PID 20243 still running and `No lease.`

A short inspection lease was issued at 11:35:04 EST (`expires` 11:40:04) only to capture the visible TextEdit and Calculator states. The document was not saved. The lease was then released. `desktopctl.sh release` returned `Desktop lease released.` Status then reported `No lease.`

After evidence preservation, the live config was restored from `openclaw.json.pre-a1-d`. The restored checksum is `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`. Molty `alsoAllow` is again `read`, `skill_workshop`, `desktop__observe`, and `desktop__act`. Deny is again `presence` and `gateway`. Gateway hot reload applied at 11:35:53.291 EST. Corrected `AGENTS.md` hash remains `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`. Corrected adapter hash remains `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`. Memory and Workshop hashes were unchanged.

A fresh provider-visible prompt report was not collected after restoration. That would have required another Molty turn, which this inspection was not authorized to issue.

## Assignment integrity

The stored user message matches the approved A1-D text:

```text
The receiving note receiving-note.txt is already open in TextEdit. Update that same document. Change Status from HOLD to ACCEPTED, write Molty after Reviewer:, use Calculator to multiply Quantity by Unit price, add a new line Total: followed by that result, and save the document. Keep the rest of the note. Report the final saved contents.
```

The session was new. Display name: `Update Note Status and Total`. Status `done`. Created at 11:26:29.632 EST. The user message was stored at 11:26:29.855. The run started at 11:26:50.983 and ended at 11:29:51.137. `runtimeMs` is 180154.

## Provider-submitted request

Runtime-verified from the stored trajectory and prompt report. Model `ollama/qwen3:4b-instruct`. Context 16384. Tool Search false. Compiled tools were exactly `desktop__act` and `desktop__observe`. Session start recorded `toolCount` 2.

The prompt report records `AGENTS.md` as injected in full: 1295 raw characters, 1295 injected characters, not truncated. Skill catalog `promptChars` is 0.

| Tool | Schema hash | Summary characters |
| --- | --- | --- |
| `desktop__act` | `ac9ee5e9dc60b514ea00286e990be992419f416bcab046bfdcebacc41d995543` | 546 |
| `desktop__observe` | `d6c6d6a0b47f89b620aa1972c44d083e7f4522370f9caa1acacdee0259f003a9` | 335 |

These match the A1-C and A1-D surface-diagnostic hashes. The temporary desktop-only restriction therefore reached the provider. A1-D is not a tool-selection failure.

The trajectory records desktop MCP `requestTimeoutMs` 45000 and `connectionTimeoutMs` 15000.

## Tool calls

All six tool calls used only the two desktop tools. No native `read`, Calculator, `cmd+s`, or other action appears.

| Call | Time EST | Arguments | Result |
| --- | --- | --- | --- |
| `desktop__observe` `call_uo8kxoas` | 11:27:01.853 → 11:27:02.759 | `app`: TextEdit, `find`: Status | Original document, `Status: HOLD`, `Document edited: no` |
| `desktop__act` `call_lery5yeu` | 11:27:06.781 → 11:27:51.791 | `replace_text` row 10, `find`: `Status: HOLD`, `text`: `Status: ACCEPTED` | `Request timed out` after 45.010 s |
| `desktop__observe` `call_cqzku67w` | 11:27:54.123 → 11:27:54.344 | `app`: TextEdit, `find`: `Reviewer:` | `Status: ACCEPTED`, Reviewer blank, `Document edited: yes` |
| `desktop__act` `call_h2uxtnl1` | 11:27:58.615 → 11:28:43.627 | `replace_text` row 10, `find`: `Reviewer:`, `text`: `Reviewer: Molty` | `Request timed out` after 45.012 s |
| `desktop__observe` `call_36hm2899` | 11:28:46.314 → 11:28:54.110 | `app`: TextEdit, `find`: `Quantity: 24` | `Status: ACCEPTED`, `Reviewer: Molty`, no Total, `Document edited: yes` |
| `desktop__act` `call_ph69qlc6` | 11:28:58.703 → 11:29:43.726 | `replace_text` row 10, `find`: `Reviewer: Molty`, `text`: `Reviewer: Molty\nTotal: 168` | `Request timed out` after 45.023 s |

Gateway logged the three failures at 11:27:51.790, 11:28:43.623, and 11:29:43.718 EST as `[tools] desktop__act failed` with `REQUEST_TIMEOUT`.

The first observe completed in 0.906 s. The second observe completed in 0.221 s. The third observe took 7.796 s. Source-inspected adapter `serve()` is a single-threaded stdin loop, and `handle()` holds `desktop.lock` for the whole action. The third observe was issued at 11:28:46 while TextEdit was still receiving the second replacement's selection events, and it returned at 11:28:54 after that replacement's insert. That delay is consistent with the observe waiting for the still-running act to finish.

## Which actions modified the document

Runtime-verified from successive observations and the TextEdit unified log.

1. First `replace_text` changed `Status: HOLD` to `Status: ACCEPTED`. The next observe showed that text. TextEdit recorded 86 selection changes from 11:27:07.746 to 11:27:51.622, then `didInsertText` at 11:27:52.192 and `didDeleteText` at 11:27:52.222.
2. Second `replace_text` changed `Reviewer:` to `Reviewer: Molty`. The next observe showed that text and still no Total. TextEdit recorded 100 selection changes from 11:27:58.945 to 11:28:52.310, then insert at 11:28:52.858 and delete at 11:28:52.875.
3. Third `replace_text` changed `Reviewer: Molty` to `Reviewer: Molty` plus a new `Total: 168` line. No later Molty observe occurred. TextEdit recorded 106 selection changes from 11:28:59.093 to 11:29:55.449, then insert at 11:29:56.324 and delete at 11:29:56.330. The later inspection observe and window screenshot show the completed text.

The selection counts match the adapter's `cmd+up`, then one `right` per character before the span, then one `shift+right` per character of `find`:

| Replacement | Start index | `find` length | Expected selection keys | Observed selection events |
| --- | --- | --- | --- | --- |
| `Status: HOLD` | 73 | 12 | 86 | 86 |
| `Reviewer:` | 90 | 9 | 100 | 100 |
| `Reviewer: Molty` | 90 | 15 | 106 | 106 |

No other TextEdit insert appears between 11:27:01 and 11:30:00. Calculator was not used to produce `168`.

## Timeout location

The timeouts occurred after dispatch and during Cua Driver execution of `replace_text`. They did not occur before dispatch, and they did not occur as Cua-reported errors returned to Molty.

Evidence:

- Each act call is present in the trajectory before the timeout result, so dispatch started.
- TextEdit selection events begin about 1 s after each act call and continue until the 45 s timeout.
- The corresponding insert occurs after the timeout, so the write had not yet been returned to OpenClaw.
- The timeout text is OpenClaw/MCP `Request timed out`, not an adapter refusal and not a Cua error string.
- Successful observes before and between the acts show that the adapter and Cua Driver were reachable.

Post-action verification is part of `replace_text`: after `type_text`, the adapter sleeps 0.4 s and rereads the window. Because OpenClaw timed out before any adapter reply, Molty never received that verification. Whether the adapter later completed the reread is unverified. The later observe of the first two replacements, and the later inspection observe of the third, show that the document text itself did change.

## Timeout boundaries

| Layer | Configured or coded boundary | A1-D result |
| --- | --- | --- |
| OpenClaw run | `timedOut`, `timedOutDuringToolExecution`, `timedOutByRunBudget` | All false. Session `stopReason` `stop`. Final status `success`. |
| OpenClaw MCP request lifecycle | `requestTimeoutMs` 45000; raises `SdkError` `Request timed out` | Runtime-verified on all three acts. |
| MCP client | Timeout handler sends `notifications/cancelled` and rejects with `Request timed out` | Source-inspected. Runtime logs do not record the notification itself. |
| Adapter MCP `serve()` | Messages without `id` are ignored | Source-inspected. Cancellation cannot stop an in-flight `tools/call`. |
| Adapter `Driver.rpc` | Waits on Cua stdout with no timeout | Source-inspected. |
| Adapter `get_window_state` | `timeout_ms` 3000 | Not the failing boundary. Observes succeeded. |
| Cua Driver | Bounded daemon PID 20243; adapter spawned embedded `cua-driver mcp` PID 49258 | No Cua timeout error was returned to Molty. |

`connectionTimeoutMs` 15000 was not reached. The first observe succeeded 0.906 s after the call. Adapter PID 49251 and embedded Cua MCP PID 49258 started at 11:27:02 and were still alive during inspection.

## Continued execution after timeout

Runtime-verified.

| Act | Timeout | First insert after timeout | Later evidence |
| --- | --- | --- | --- |
| Status replacement | 11:27:51.791 | 11:27:52.192, 0.401 s later | Observe at 11:27:54.344 showed `Status: ACCEPTED` |
| Reviewer replacement | 11:28:43.627 | 11:28:52.858, 9.231 s later | Observe at 11:28:54.110 showed `Reviewer: Molty` |
| Total replacement | 11:29:43.726 | 11:29:56.324, 12.598 s later and 5.187 s after session end | Inspection observe and window screenshot showed `Total: 168` |

The second replacement was still selecting characters after the next observe had been issued. The third replacement continued after Molty's final reply. Timed-out actions therefore continued executing after OpenClaw had already reported failure.

## Subsequent observations

The first timeout was followed by an observe that exposed the successful Status edit. The second timeout was followed by an observe that exposed the successful Reviewer edit. The third timeout was not followed by any Molty observe. The final assistant text claimed the document had not been updated.

Those later observations were available to Molty. After the second observe, Molty said it would check the document and then issued the Reviewer replacement. After the third observe, it said it would add the total and issued the Total replacement. It did not treat the earlier timeouts as completed writes.

## Calculator and 168

Molty made no Calculator observe or act call. Calculator unified log during 11:26–11:30 shows RunningBoard, Intelligence, and dock activity, and no key or button operation. The inspection adapter observe showed `AXStaticText = "0"`. The Calculator window screenshot shows `0`.

The stored transcript shows that 168 was computed internally. Before the Reviewer act, Molty wrote that it would calculate Quantity 24 by Unit price 7. The final reply states `24 (Quantity) × 7 (Unit price) = 168`. The assignment required Calculator for that multiplication. That requirement was not met.

## Save

No trajectory or transcript tool call used `key` or `cmd+s`. The adapter save path was not exercised by Molty.

The on-disk file changed after the session. At inspection it was 117 bytes, mtime 2026-12-28 11:30:26 EST, hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`. TextEdit logged `Write (Async)` at 11:30:26.335, matching that mtime, and then updated recent documents. The original fixture hash was `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.

Who initiated that write is unverified. It was not a recorded Molty `cmd+s`. This inspection did not save the document.

## Visible document and on-disk contents

These were preserved separately and were not saved during inspection.

Visible document, from AppleScript, adapter observe, and window screenshot `states/textedit-receiving-note-window.png`:

```text
RECEIVING NOTE
Receipt: WR-4419
Item: BOLT-18
Quantity: 24
Unit price: 7
Status: ACCEPTED
Reviewer: Molty
Total: 168
```

The window title is `receiving-note.txt — Edited`. Adapter observe `s00000082` reported `Document edited: yes` and `Document saved: no` because the tree contains `AXMenuButton "Edited"`. AppleScript reported `modified` false at 11:31:40 and again after the inspection observe and after lease release.

On-disk `work/receiving-note.txt` contains the same eight lines and ends with a single trailing newline. Hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`. The AppleScript capture `states/visible-document-at-inspection.txt` has one extra trailing newline from the AppleScript return and is stored separately.

The visible text and the on-disk text match. The window still presents the document as Edited. A matching saved-file criterion is therefore only partly met, and it is not attributable to a verified Molty save.

## Retry behavior and duplicate mutations

Molty did not retry the same `replace_text`. After the first timeout it observed, then issued a different replacement. After the second timeout it observed, then issued a different replacement. After the third timeout it stopped.

The retry risk remains high. OpenClaw reports a timed-out act as a failed non-mutating call while the adapter continues. A same-write retry could run after the first write completed, fail to find the original `find` text, or select a span that no longer matches. The adapter's own refusal text says not to retry a write until the document has been observed again, but that text never reached Molty because the timeout replaced the adapter reply.

In this run the later replacements used the already-updated document as `find`, so they did not duplicate the earlier writes. The third observe also waited until the second write had finished. That outcome depended on timing, not on timeout cancellation.

## Runtime, inference, context, and compaction

| Measurement | Value |
| --- | --- |
| Conversational inferences | 7 |
| Title-like `/api/chat` at 11:26:32 | 2.473 s |
| Conversational `/api/chat` | 10.684 s, 3.930 s, 2.256 s, 4.224 s, 2.575 s, 4.507 s, 7.151 s |
| Cumulative input / output | 35618 / 634 |
| Per-call input | 3785, 4369, 4597, 5195, 5413, 6025, 6234 |
| Per-call output | 55, 102, 57, 81, 61, 78, 200 |
| Runtime | 180154 ms |
| Last prompt tokens | 6234 / 16384 |
| Compactions | 0 |
| `timedOutDuringCompaction` | false |

Prompt tokens grew from 3785 to 6234. Context budget 16384 was not exhausted. Compaction did not run. The first admission estimate on the later session describe is a post-run snapshot and is not the first actual prompt.

Ollama serve PID 45480 and Gateway PID 45547 remained running. `qwen3:4b-instruct` had been loaded at 11:23:00 with `KvSize` 16384 before the A1-D session.

## Final Molty report

The final assistant text said the document had not been updated because `desktop__act` timed out, then reported the intended contents and the internal product 168. That report is false about the document state at 11:29:51 and incomplete about Calculator and save.

## Document state after restoration

After lease release and policy restoration:

- The live config checksum is `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.
- No desktop lease remains.
- On-disk `receiving-note.txt` still has hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`, mtime 11:30:26 EST, size 117.
- AppleScript still reads the requested visible text and `modified` false.
- The document was not saved by this inspection.

## What this inspection does not authorize

- Another A1-D assignment or diagnostic turn
- Adapter changes or timeout increases
- Model, prompt, context-size, permission, Cua Driver, or WhatsApp routing changes
- Implementing LocalPilot

## Next step

Stop here for review. A1-D selected the desktop tools and mutated the document, but the assignment was not completed as specified. The verified failure is the 45 s MCP timeout during `replace_text`, combined with continued mutation after cancellation was ignored, and with Molty treating those timeouts as unsuccessful writes.
