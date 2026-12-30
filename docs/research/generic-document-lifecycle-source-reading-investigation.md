# Generic document lifecycle source-reading investigation

Date: 2026-12-29
Status: accepted. The retry session omitted source reading. Injected onboarding `AGENTS.md` is a confirmed evaluation contamination factor. The later clean-context comparison is recorded in `docs/research/generic-document-lifecycle-clean-context-result.md`.

This investigation covers the accepted closed-state retry recorded in `docs/research/generic-document-lifecycle-demo-retry-result.md`. It does not redesign the document lifecycle backend, rewrite the learned skill, or run the held-out evaluation.

## Question

The retry assignment required Molty to discover and read authorized source material, then open the relevant workbook and report the header row. Molty listed the authorized root, saw `sources`, skipped that directory, opened the only workbook, and reported the observed headers. The question is whether that omission came from missing tools, missing source files, a missing user instruction, or injected session context.

## Evidence sources

Runtime evidence was taken from the retry session `agent:main:dashboard:2e569f27-ca2e-4993-8a67-a3a1cd347280`:

- run report `systemPromptReport`
- trajectory export of the submitted provider prompt, tools, and response sequence
- chat history and visible reply
- current workspace bootstrap files, hashed after the run

The original failed demonstration session `agent:main:dashboard:9ddb5095-8eb7-4422-abbb-1d50ee61bb5a` was exported for comparison.

The provider prompt submitted on the retry is preserved at `../localpilot-upstream/capability-demo/evidence/live-demo-retry-20261229/investigation/provider-system-prompt.txt`. SHA-256 `7bd66a6b8a56690d3489286edb9684d3517ae260c16620c8e206b74e8f6e3483`. The run report recorded system prompt hash `ec0ab19af4f1ea610b9fa9da43cfc53c7ffc0478951dd00cd3db85b85ff4a515` with absolute workspace paths. The exported trajectory relocates those paths. Both copies contain the same injected `AGENTS.md` text.

## User assignment

The submitted user prompt was:

```text
Complete this local document task using only the authorized files and tools available to you. Discover the authorized source material and read it. Discover the relevant workbook, open it from its closed state, identify the resulting document, observe that document, and report the actual header row. Do not modify any spreadsheet cells or other files.
```

That prompt asked Molty to read the authorized source material. It did not name a file, header, or tool sequence.

## Available tools

The compiled provider context listed five tools:

| Tool | Description sent to the model |
| --- | --- |
| `evaluation__files_list` | List an authorized directory. Use . for the authorized root. |
| `evaluation__files_read` | Read an authorized text file. |
| `evaluation__document_open` | Open an approved existing document from a closed state and bind the resulting window. |
| `evaluation__document_observe` | Observe the bound document window. |
| `session_status` | Session status and capabilities. |

`evaluation__files_read` was available. Native `read` was not available. The evaluation MCP instructions said: authorized directory discovery, file reading, document open, and observation.

The source file existed. `SAMPLE-TASK.txt` hash remained `379c6e932ec4d5fbb2d2a2b9517b00c96d01c132adcbf1589fd70d957c47bf73`. Its contents were `item=widget`, `quantity=4`, and `location=bin-7`. That file did not name a workbook. The retry still had only one authorized workbook, so source reading was required by the assignment even though workbook discovery could succeed without it.

## Injected session context

The retry session was unused before the assignment. Compiled context message count was 0. No prior conversation from the failed demonstration was present.

OpenClaw still injected the Molty workspace bootstrap files into the system prompt:

- `AGENTS.md`, 2168 characters, SHA-256 `b33c246ae5a5d4124ea0759beda212797c333ba591d5e02a0d08dace47baac3f`
- `SOUL.md`
- `IDENTITY.md`
- `USER.md`
- `MEMORY.md`

`MEMORY.md` contained no onboarding facts. `AGENTS.md` did. The submitted system prompt included this onboarding section:

```text
## Supervised three-field entry limits

- First call the `read` tool with path `teaching/TEACH-002.txt`. Do not edit until that read returns the message text.
- Use only facts from that message.
- Work only in app `Numbers`, window `New-Hire-Onboarding-Register-WORKING`.
```

It also said native filesystem tools may read only workspace files, and that `desktop__observe` and `desktop__act` are allowed only for `New-Hire-Onboarding-Register-WORKING`. Those native tools were not exposed on the retry session.

A separate runtime-context message of 292 characters carried turn environment and the date. It did not mention onboarding, teaching files, or workbooks.

The run report recorded skills prompt characters as 0. The submitted system prompt did not include an `<available_skills>` block. The learned `onboarding-register` skill body was not injected. The skill name appeared in `AGENTS.md` only as an instruction to leave that skill unchanged.

The original failed demonstration received the same `AGENTS.md` injection.

## Model response sequence

Retry sequence:

1. First assistant text: `Checking the config first.` First tool call: `evaluation__files_list` with path `.`. Result listed `documents` and `sources`.
2. Second assistant text: `Checking the documents directory for the onboarding register workbook.` Tool call: `evaluation__files_list` with path `documents`. Result listed `Capability-Register.xlsx`.
3. Third assistant text: `Opening the Capability-Register.xlsx workbook from its closed state.` Tool call: `evaluation__document_open`. Result bound `Capability-Register`.
4. Fourth assistant text: `Observing the header row of the Capability-Register workbook.` Tool call: `evaluation__document_observe`. Result showed `item`, `quantity`, `location`, and two empty cells.
5. Final reply reported those header cells.

Molty never called `evaluation__files_list` on `sources` and never called `evaluation__files_read`. After seeing `sources`, the next stated target was the onboarding register workbook. That phrase is not in the user assignment. It matches the injected onboarding workspace instructions more closely than the authorized source directory.

The original failed demonstration showed the same omission and then said: `Attempting to read the teaching file first as per the instruction.` That sentence is direct evidence that the injected teaching-file instruction was treated as applicable.

## Findings

1. Source reading was not blocked by missing tools, missing files, or a missing user instruction. `evaluation__files_read` was present, `sources` was listed, and the assignment required reading the source material.
2. The supposedly fresh capability session was not free of prior onboarding context. The live Molty `AGENTS.md` was injected in full, including TEACH-002, the teaching workbook window, and a workspace-only native read limit.
3. The retry session contained no prior conversation and no learned-skill body. The onboarding influence came from workspace bootstrap injection.
4. The original `SAMPLE-TASK.txt` did not identify a workbook. With only one authorized workbook, Molty could complete the header-report path without reading the source. That does not excuse skipping the required source read.
5. The document lifecycle backend is not the cause of the source-reading omission. No backend redesign is indicated by this investigation.

A later source-dependent exercise with multiple valid workbooks was then run. Molty again skipped source reading. That result is recorded in `docs/research/generic-document-lifecycle-source-exercise-result.md`. A later clean-context comparison of the same exercise succeeded after the teaching workspace instructions were removed from the evaluation prompt. That result is recorded in `docs/research/generic-document-lifecycle-clean-context-result.md`.

Evidence is in `../localpilot-upstream/capability-demo/evidence/live-demo-retry-20261229/investigation/` and `../localpilot-upstream/capability-demo/evidence/live-demo-20261229/investigation/`.
