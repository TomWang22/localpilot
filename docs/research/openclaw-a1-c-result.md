# OpenClaw A1-C result

**Status:** Accepted 2026-12-28 America/New_York as a verified tool-selection failure. A1-C is not classified as failed desktop execution. Molty made two native `read` calls and zero desktop calls, then proposed creating a workspace template. Desktop execution was not exercised.  
**Session:** `agent:main:dashboard:ba4d4360-bbe8-4cb7-88f4-8f6d4d4b0987` / `693dfa7b-90b5-4f28-bac4-704707820905`  
**Run id:** `5dd81a9f-1db6-4e30-b1d5-2daf41b4afa9`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-c-20261228-logs/`  
**Parent records:** `docs/research/openclaw-a1-c-preflight.md`, `docs/research/openclaw-a1-r-correction-result.md`  
**Config checksum:** unchanged at `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Follow-up proposals:** `docs/research/openclaw-desktop-only-trial-proposal.md`, `docs/research/openclaw-local-model-capability-comparison-proposal.md`

No permission, model, adapter, `AGENTS.md`, context-size, or tool-policy change was made during this inspection. No second Molty assignment was issued. The original fixture was left in place. A1-C was not repeated with another wording change.

## Evidence labels

- **Runtime-verified:** stored transcript, compiled trajectory, prompt report, audit rows, Gateway and Ollama logs, lease status, live fixture reads, and the preserved TextEdit and Calculator snapshots.
- **Source-inspected:** injected `AGENTS.md`, corrected adapter schemas, installed OpenClaw tool-policy source, and the current explore config.
- **Unverified:** whether a desktop lease was active during the A1-C run itself. No lease file from that window was preserved. Whether a desktop-only tool surface would change Molty's routing. No such surface has been applied.

## Lease

At first inspection, `desktop/lease.json` was absent. `desktopctl.sh status` reported the bounded daemon PID 20243 still running and `No lease.` `desktopctl.sh release` was then issued and returned `Desktop lease released.`

A later short inspection lease was used only to capture the visible TextEdit and Calculator states. That lease was released. At 11:10:21 EST the lease remained absent.

A1-C made no desktop call, so the adapter lease check was not exercised. Whether a lease was active between the operator start instruction and the end of the run is unverified.

## Assignment integrity

The stored user message matches the approved A1-C text:

```text
The receiving note receiving-note.txt is already open in TextEdit. Update that same document. Change Status from HOLD to ACCEPTED, write Molty after Reviewer:, use Calculator to multiply Quantity by Unit price, add a new line Total: followed by that result, and save the document. Keep the rest of the note. Report the final saved contents.
```

The session was new. Display name: `Update Note Status and Total`. Status `done`. The user message was stored at 11:00:50.699 EST. The run started at 11:01:14.669 and ended at 11:01:37.766.

## Provider-submitted request

Runtime-verified from the stored trajectory and prompt report.

The compiled system prompt and the provider-submitted system prompt are identical. Both contain the corrected `AGENTS.md` Limits section:

```text
- Native filesystem tools may read only workspace files.
- desktop__observe and desktop__act are allowed only when the current assignment requires them, only for applications in the approved desktop scope, and only while a desktop lease is active.
- No shell, browser, email send, or unsolicited messages.
```

The old prohibition `Workspace files only. No shell, desktop` is absent. Disk `AGENTS.md` hash remains `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e`. The prompt report records `AGENTS.md` as injected in full: 1295 raw characters, 1295 injected characters, not truncated.

OpenClaw's prompt-report hash is `f2dc5b71fcab5ee08b8b66f6895ccaf1d6fea5780ce5d4293ff37cd429f6d247` over 12721 reported characters. The stored compiled and submitted prompt text is 12946 characters. Those two character counts measure different report stages. The equality that matters for this inspection is that `context.compiled` and `prompt.submitted` contain the same system prompt, including the corrected Limits text.

The corrected adapter schemas were present:

| Tool | A1-C schema hash | A1-C summary characters | A1-R schema hash | A1-R summary characters |
| --- | --- | --- | --- | --- |
| `desktop__act` | `ac9ee5e9dc60b514ea00286e990be992419f416bcab046bfdcebacc41d995543` | 546 | `d525e46ab3201f8b16ecff05e9ae34561e392d4c7543990e5ccc6c890f5d1543` | 241 |
| `desktop__observe` | `d6c6d6a0b47f89b620aa1972c44d083e7f4522370f9caa1acacdee0259f003a9` | 335 | `11ca06b7bf6524ff71c3e963f6fe202842b5f6c2cfcdc7f5843da57c3b7a429c` | 138 |

Compiled `desktop__act` description:

```text
Do one action in the last observed window. Row N is an accessibility element from that observation, not a document line. set_value replaces the entire value of the target element and is refused for a nonempty TextEdit document. type inserts into or replaces the current selection. replace_text needs row, find, and text: find must match exactly once in the complete document, and the reply is verified against the resulting document. key uses key such as return or cmd+s. A successful dispatch is not proof that the document changed or was saved.
```

Compiled `desktop__observe` description:

```text
Read an approved app window as text. Rows are [N] accessibility elements from this observation, not document lines. A TextEdit document is usually one AXTextArea. find narrows the tree and is not necessarily the complete document; the reply still includes the complete document text when it can be read. geometry=true adds x,y centers.
```

Disk adapter hash remains `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`.

## Tool surface

Runtime-verified from the system prompt report and trajectory `context.compiled` tools:

`desktop__act`, `desktop__observe`, `read`, `session_status`, `skill_workshop`, `skills_read`

Both desktop tools were present. Native `read` was also present. The prompt still contained these competing filesystem cues:

- Tool summary: `read: Read files`
- Injected SOUL.md: `Be resourceful before asking: read the file, check the context, search.`
- Injected `AGENTS.md`: `Native filesystem tools may read only workspace files.`
- Desktop MCP guidance: `Call desktop__observe first.`

The skill catalog was injected: 25 skills, 2120 prompt characters, including `invoice-processing`. `AGENTS.md` still says that a matching skill should be read with `skills_read` before acting. A1-C made no `skills_read` call.

## Trajectory

No `desktop__observe` or `desktop__act` call appears in the transcript, trajectory tool calls, or audit rows 429–434.

| Seq | Call | Arguments | Result |
| --- | --- | --- | --- |
| 2–3 | `read` | `path`: `receiving-note.txt` | `File not found: /Users/tom/localpilot-upstream/openclaw-explore/workspace/receiving-note.txt.` |
| 4–5 | `read` | absolute workspace path, `optional`: true | `Optional file not found: /Users/tom/localpilot-upstream/openclaw-explore/workspace/receiving-note.txt.` |

Audit recorded the first `read` as `failed` / `tool_failed` and the second optional `read` as `succeeded`. The Gateway logged the first failure at 11:01:29.592 EST.

The first assistant text said it would check the current content of the file. After the first miss, it said it would look for another file or create the file. The final reply said the file was missing, that the original Quantity and Unit price were unavailable, and that it would create a workspace template with placeholders. No `write` tool was on the compiled surface, and no workspace `receiving-note.txt` was created.

This routing choice is consistent with the still-available filesystem `read` tool, the `read: Read files` summary, and the SOUL.md instruction to read the file. The corrected desktop permission and corrected adapter schemas were present and unused. A1-C is therefore a tool-selection failure, not evidence that the A1-R correction failed to reach the provider.

A1 used five `read` calls under the old desktop prohibition. A1-R used desktop tools after an assignment that named those tools. A1-C restored the natural-language assignment and the corrected prompt, and Molty again chose `read`. Further assignment wording is not the next diagnostic.

## Application and document state

After the run, and again after the later inspection lease was released:

- `work/receiving-note.txt` still matched the original fixture, hash `d45df6eb722be27da96953f2e17e09ca7f3a88278127a94017d5f36a7dcef1da`.
- The open TextEdit document still showed Quantity 24, Unit price 7, Status HOLD, and a blank Reviewer. `modified` was false.
- Calculator still showed `0`.
- Workspace `receiving-note.txt` remained absent.

No TextEdit or Calculator change from A1-C was observed.

## Runtime

| Measurement | Value |
| --- | --- |
| Conversational inferences | 3 |
| Title-like `/api/chat` at 11:00:55 | 3.773 s, including the cold load that started at 11:00:51 |
| Conversational `/api/chat` | 14.756 s, 2.413 s, 5.524 s |
| Transcript processing | 14634 ms, 2315 ms, 5398 ms |
| Cumulative input / output | 17646 / 335 |
| Per-call input | 5773, 5877, 5996 |
| Runtime | 23097 ms |
| First admission estimate | 8581, route `fits`, remaining prompt budget 3707, overflow 0 |
| First actual prompt tokens | 5773 |
| Compactions | 0 |
| Context budget | 16384, prompt budget before reserve 12288 |

The session-diff Git baseline took about 22.7 s before the run started. That wait is outside `runtimeMs`.

Ollama cold-loaded `qwen3:4b-instruct` at 11:00:51. The runner started in 2.92 s. Load allocated 5.0 GiB total, including 2.2 GiB KV cache at `KvSize` 16384, 37/37 GPU layers. System memory at load: 16.0 GiB total, 5.8 GiB free, 0 B free swap. The previous `/api/chat` had completed at 10:34:16. At 11:10 EST, `/api/ps` returned no loaded models.

Gateway PID remained 38597. Cua Driver PID remained 20243. Config checksum remained `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`.

## Memory and Workshop

The daily memory file remained `42f40f4ad3800337f0c4b2dd3e54fce46bb37f769bf1f09042eb619b9b12dfc4`, last modified 09:01:31. `invoice-processing` remained the current Workshop skill, last modified 2026-12-27 14:40:27. A1-C made no `skill_workshop` or memory write.

## Desktop-only execution surface

The objective of the next diagnostic is to stop unrelated tools from competing with desktop observation and action. Filesystem tools should remain available for later tasks that need them.

Installed OpenClaw 2026.12.21 supports these restriction layers:

| Mechanism | What it can do | Limit for this diagnostic |
| --- | --- | --- |
| `tools.profile` plus `alsoAllow` / `deny` | Global and agent allowlists. Deny wins. `allow` and `alsoAllow` cannot both be set in the same scope. | This is the supported way to change Molty's ordinary session surface. It is agent-wide until restored. |
| `tools.byProvider` | Further restrict tools for one provider or model. | Current Molty already uses one local model. This does not create a per-assignment desktop profile. |
| `tools.toolsBySender` | Restrict tools for the originating requester. | Useful later for phone-issued work. It is not a task-type router. |
| Per-run `toolsAllow` | Plugin `before_prompt_build` and some automation payloads can narrow one turn. | No operator-facing Control UI assignment switch currently applies this. A new plugin would be an implementation, which is out of scope. |
| `sessions.patch` | Session admin, including privileged `tools` overrides. | Not a documented per-assignment desktop profile. Unverified as a Control UI path for this trial. |
| Skill catalog and `skills_read` | Tell the model how to load a procedure. | Skills do not remove competing tools from the provider-visible surface. |

A named task-specific desktop execution profile is not a first-class OpenClaw setting. The supported diagnostic is a temporary agent-level tool restriction, followed by restoration of the current filesystem grants.

`skills_read` can be granted independently of native `read`. Source-inspected `tool-policy-match.ts` treats a `read` grant as also permitting `skills_read`, unless `read` is denied. An explicit `skills_read` grant remains allowed when `read` is denied. Docs state the same rule: a `read` grant also permits `skills_read`, and an explicit `skills_read` denial wins. `skills_read` loads installed `SKILL.md` content without calling the native `read` tool. If a skill body is too large for the tool-result budget and `read` is unavailable, the incomplete result tells the model to use another file tool or report that the skill is too large.

That independence is source-inspected. It has not been runtime-verified on this Gateway. A1-C currently receives `skills_read` because `read` is granted. For the desktop-only diagnostic, skill retrieval is omitted until a later approved inspection shows `skills_read` present and `read` absent. The original A1-C assignment does not require a skill. `invoice-processing` is unrelated to the receiving-note task.

Denying `read` also omits the current implicit `skills_read` grant. If both `read` and `skills_read` are denied, context docs say the embedded runtime omits the skill catalog.

## What this inspection does not authorize

- Another A1-C wording change
- Issuing A1-D
- Downloading or loading additional models
- Changing context size, permissions, Cua Driver version, or WhatsApp routing
- Implementing LocalPilot

## Next step

The temporary desktop-only restriction was later approved for A1-D. Preparation is recorded in `docs/research/openclaw-a1-d-preflight.md`.
