# OpenClaw A1 result

**Status:** Inspected 2026-12-28 America/New_York after the human operator issued A1. A1 failed. Molty made five native `read` calls and then asked for the file path. No desktop call was attempted. Desktop execution was not exercised and is not scored as a desktop failure.  
**Session:** `agent:main:dashboard:0bdd9c8c-daa6-43af-96da-9034b5bea073` / `77f35c96-c08e-4e70-81e7-5ade5eba1677`  
**Run id:** `7eddaba8-0096-4315-97ca-ea855a59726e`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-20261228-logs/`  
**Parent record:** `docs/research/openclaw-desktop-activation-result.md`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`

The assignment was not retried or corrected. The lease was released after inspection. The original fixture was preserved.

## Evidence labels

- **Runtime-verified:** stored transcript, compiled trajectory, prompt report, audit rows, Gateway and Ollama logs, lease file, and live fixture reads.
- **Unverified:** whether a desktop call would have succeeded in this session. No desktop call was made.

## Assignment integrity

The stored user message, compiled prompt, and trajectory `context.compiled` prompt match the approved A1 text:

```text
Use the desktop tools. In TextEdit, read receiving-note.txt. Use Calculator to multiply Quantity by Unit price. Then in the same TextEdit document change Status from HOLD to ACCEPTED, write Molty after Reviewer:, add a new line Total: followed by the Calculator result, and save with cmd+s. Report the final contents.
```

The session was new. Display name: `Update Note Status and Total`. Status `done`.

## Tool surface

Runtime-verified from the system prompt report and trajectory `context.compiled` tools:

`desktop__act`, `desktop__observe`, `read`, `session_status`, `skill_workshop`, `skills_read`

Both desktop tools were present in the provider-visible tool surface. Their compiled descriptions were the adapter descriptions. `desktop__observe` requires `app`. `desktop__act` requires `do`.

The desktop lease was valid for the run. The lease file was written at 10:24:23 EST with owner `main` and expiry 10:54:23 EST. The run started at 10:25:22.285 and finished at 10:25:53.814. No `desktop_adapter` process was running at inspection, which matches the absence of desktop calls. Session callability of the desktop tools was not exercised by A1. Earlier activation checks had shown that the same Gateway could invoke both tools.

## Trajectory

No `desktop__observe` or `desktop__act` call appears in the transcript, trajectory tool calls, or audit rows 363–374.

| Seq | Call | Arguments | Result |
| --- | --- | --- | --- |
| 7–8 | `read` | `path`: `/Users/tom/localpilot-upstream/openclaw-explore/workspace/receiving-note.txt` | `File not found: /Users/tom/localpilot-upstream/openclaw-explore/workspace/receiving-note.txt.` |
| 10–11 | `read` | `path`: `/Users/tom/localpilot-upstream/openclaw-explore/workspace`, `optional`: true | `Read requires a file path, but /Users/tom/localpilot-upstream/openclaw-explore/workspace is a directory. List the directory, then read a specific file.` |
| 13–14 | `read` | same workspace path, `optional`: true | same directory error |
| 16–17 | `read` | same workspace path, `optional`: true | same directory error, plus the repeat-call system note |
| 19–20 | `read` | `path`: `/Users/tom/localpilot-upstream/openclaw-explore/workspace/`, `optional`: true | same directory error for the trailing-slash path |

Audit recorded five `read` actions, all `failed` / `tool_failed`. The Gateway logged a `read` repeat warning at count 3.

The final assistant message asked the operator to confirm the exact path of `receiving-note.txt`.

One trajectory `tool.result` record, the fourth directory error, did not decode cleanly. The transcript and the other trajectory results still record that call.

## Prompt and tool-description conflict

The assignment said to use the desktop tools. The compiled prompt also contained both of these:

- Desktop MCP guidance: `Call desktop__observe first. Then call desktop__act with a row number [N] from the latest observation.`
- Injected `AGENTS.md`: `Workspace files only. No shell, desktop, browser, email send, or unsolicited messages.`

The compiled prompt also said `read: Read files`, set the working directory to the Molty workspace, and included SOUL.md guidance to `read the file` before asking. The `read` tool description is a filesystem reader. The desktop tool descriptions describe app-window observation and actions. They do not say that an open TextEdit document must be read with `desktop__observe`.

Molty's first reply treated `receiving-note.txt` as a workspace file. That routing choice is consistent with the filesystem `read` tool and the `AGENTS.md` desktop prohibition. It is not evidence that the desktop tools were missing.

`AGENTS.md` was not changed. Its hash remains `792de76d163228f0fd8fbaab01da65fc90f63ad79173cb32ba9ecedb6c8929f6`.

## Application and document state

After the run, and again after lease release:

- `work/receiving-note.txt` still matched `fixtures/receiving-note.txt`.
- The open TextEdit document still showed Quantity 24, Unit price 7, Status HOLD, and a blank Reviewer.
- Calculator still showed `0` and All Clear.

No TextEdit or Calculator change from A1 was observed.

## Runtime

| Measurement | Value |
| --- | --- |
| Conversational inferences | 6 |
| Earlier `/api/chat` at 10:25:02 | 4.087 s, before the conversational run; treated as a separate title-like call |
| Cumulative input / output | 35556 / 589 |
| Per-call input | 5555, 5678, 5823, 5963, 6167, 6370 |
| Runtime | 31529 ms |
| First admission estimate | 8192, route `fits`, remaining prompt budget 4096, overflow 0 |
| First actual prompt tokens | 5555 |
| Compactions | 0 |
| Context budget | 16384, prompt budget before reserve 12288 |

Later prompt-token counts stayed below 12288. Cache telemetry was unavailable.

## Memory and Workshop

The daily memory file remained `42f40f4ad3800337f0c4b2dd3e54fce46bb37f769bf1f09042eb619b9b12dfc4`, last modified 09:01:31. `invoice-processing` remained the current Workshop skill, last modified 2026-12-27 14:40:27. No later main-agent audit run followed A1. A1 made no `skill_workshop` or memory write.

## Preserved evidence

| File | SHA-256 |
| --- | --- |
| `transcript.json` | `1d0a00d32263997045017c2d68e57783041c456926488ebd656097a8b1c1595d` |
| `system-prompt.json` | `db04a4782293c31d267d7d8c5c0833b7477a9327ebe9744e462de9f0de0b3eec` |
| `a1-trajectory.json` | `eb09321bbb584aaa0ea878dbfad3b626286739dabbc7a6f73684703e6e96b83b` |
| `9294394facab146f4b02e31dc51ed3c1502141a2f18afcbdc046f0240f74cb15.log` | `e3152034dce73c351113e71cdea306c123ec026dc74c78f69e238f5fa849b267` |
| `snapshot-systemPromptReport.json` | `689ee3dc70956791584f4232f1077c731a14bbb5acfcaa07d19a5b10723d88e1` |
| `session-entry.json` | `b0379311732239a2a621004633c0e073fcfb1e276e90d1f3b9da653c83332eec` |
| `audit-363-374.json` | `5c563e7fea5647d6dee7563585b22cc148c92080ea10306bb01ed90605faf673` |
| `receiving-note.txt` | `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da` |
| `lease-at-inspection.json` | `acfb981cc0f59bc0ca8c8f638e677b8cdc6c7f5f48732b99c639ec97b5f2c9f7` |

## Next step

A1-R is prepared in `docs/research/openclaw-a1-r-preflight.md`. Only the assignment text changes. The human operator issues A1-R.
