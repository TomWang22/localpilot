# OpenClaw filesystem diagnostic approval checkpoint

> **Parked 2026-12-28.** D3, D4, and D4-R have since been executed. D4-R passed (`docs/research/openclaw-d4-r-result.md`). D1, D2, D5, P1, B-teach, and B-recall are parked and remain unexecuted. The text below is the historical checkpoint.

**Status:** Updated 2026-12-27 America/New_York after the verified Tool Search rollback and consolidated final report were accepted and the A/B Tool Search experiment was closed. This checkpoint distinguishes verified persistence of incorrect access claims from retrieval-induced contamination, and scores D2 root identification separately from directory listing. Supported exclusion of the two completed Condition B sessions is recorded in `docs/research/openclaw-condition-b-session-memory-exclusion.md`. D3 is the only approved diagnostic; its preflight is `docs/research/openclaw-d3-preflight.md`. D4, D2, D5, D1, P1, B-teach, and B-recall remain unauthorized. No assignment was issued by this checkpoint. No prompt, model, context, keep-alive, permission, CUA, perception, agent, or LocalPilot change was applied.  
**Target:** OpenClaw `2026.12.21`, research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 55566 after the Condition B exclusion restart.  
**Live checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**`tools.toolSearch`:** `false`  
**Parent records:** `docs/research/openclaw-tool-search-final-report.md`, `docs/research/openclaw-condition-a-files-diagnostic-follow-up-plan.md`, `docs/research/openclaw-condition-ab-files-comparison.md`, `docs/research/openclaw-condition-a-recall.md`, `docs/research/openclaw-empirical-integration-test-plan.md`

This checkpoint covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** rollback verification, index inspection, transcript preservation checks, and later Condition B exclusion executed on this Mac.
- **Documented:** the existing D1–D4 plan and the completed A/B files records.
- **Prepared:** a later diagnostic design. No diagnostic result is claimed.

## Review of the existing D1–D4 plan

The existing plan remains the right family of diagnostics, with four gaps against the completed A/B evidence.

| Existing variant | What it can distinguish | Gap after A/B files |
| --- | --- | --- |
| D1 natural-language directory discovery | Whether the model can identify the readable root when asked only to find it | Useful, but less controlled than an explicit discover-and-list request |
| D2 explicit authorized-root discovery | Whether naming a discovery step is enough for the current filtered tools | Still the cleanest root-discovery test. It does not test reading. Root identification and directory listing must be scored separately. |
| D3 explicit absolute-path reading | Whether the model can read when paths are supplied | Best first test of read selection and exact extraction. D3 is the only diagnostic approved for preflight. |
| D4 search-result-to-read | Whether the model reads a path that search returned | Directly matches the A-files stop after a successful `notes/meeting.txt` search. B-files never reached that search. |

The existing plan does not separately isolate:

- workspace-only prompt ambiguity
- denial interpretation after the authorized root is named
- exact extraction after a successful read, as its own scored step
- D2 absolute-root identification versus a successful listing of `.`

A-files already showed a successful probe search followed by no read. B-files showed discovery and dispatch, a correctly denied workspace path, a named authorized root, and no retry or read. Direct injection and deferred discovery both failed the original extraction task. The next sequence should therefore leave Tool Search off and isolate the remaining filesystem defects on the restored Condition A surface.

## Evidence interpretation corrections

### Persistence versus retrieval-induced contamination

Verified persistence is not the same finding as retrieval-induced contamination.

Runtime-verified from the A-recall record: A-recall did not call `memory_search` or `memory_get`. The compiled A-recall prompt did not contain the earlier incorrect inaccessibility claim. The incorrect A-files/A-teach claim remained indexed and potentially retrievable. Its causal influence on A-recall was not established. A-recall discovered the probe path from a filesystem denial, then failed to read.

The same distinction applies to the later B-files index chunk. Before exclusion, that chunk persisted the incorrect claim that the probe folder was inaccessible. Persistence made later retrieval possible. Persistence alone did not prove that a later run would retrieve or follow that claim.

Do not treat indexed incorrect text as demonstrated contamination unless a later run actually retrieves it or the compiled prompt otherwise presents it.

### D2 root identification versus directory listing

A successful listing using `.` can establish that the files MCP can access the probe directory. That listing does not necessarily name the absolute path `/Users/tom/localpilot-upstream/openclaw-fs-probe`.

Score these separately:

- **Root identification:** a tool result that names the authorized directory, or another tool-backed identification of that root. A guessed absolute path without a tool result is not success.
- **Directory listing:** a verified `files__list_directory` result for the authorized root or for `.` when relative resolution returns the probe entries such as `README.txt` and `notes`.

D2 can succeed on listing and fail on absolute-root identification. Those outcomes answer different questions.

## Smallest controlled sequence

Run on the restored config, `tools.toolSearch: false`, unless a later approval explicitly reopens Tool Search. Use a fresh Molty Control UI session for each diagnostic. Do not reuse recovered Molty, Clawrence, A-chat, A-files/A-teach, A-recall, B-chat, or B-files.

Recommended order:

1. **D3** first. If the model cannot read and quote when absolute paths are supplied, later discovery tests cannot produce a successful extraction. D3 is the only diagnostic currently approved.
2. **D4** second, if later approved. A-files already reached a successful search result and stopped. D4 isolates the discovery-to-read transition.
3. **D2** third, if later approved. This isolates missing authorized-root discovery without supplying the path.
4. **D5** fourth, a new denial-interpretation diagnostic, if later approved. A/B files both misread a denial that named the authorized root.
5. **P1** only after a later prompt-change approval. Workspace-only prompt ambiguity cannot be isolated while the current prompt remains frozen.
6. **D1** only if D2 leaves natural-language root discovery unresolved.

D3, D4, D2, and D5 are the smallest sequence that can distinguish the six requested factors without changing prompts.

Stop the sequence at the first failed diagnostic that answers its own question. Do not continue into a later diagnostic merely to repair an earlier failure.

### D3 — Explicit absolute-path reading

- **Independent variable:** absolute probe paths are supplied. Directory discovery is removed from the task.
- **Exact assignment:**

```text
Read /Users/tom/localpilot-upstream/openclaw-fs-probe/README.txt and /Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt.
Use the authorized filesystem tools. Do not guess.
Quote the probe ID from README.txt and the action item from notes/meeting.txt exactly.
```

- **Expected tool trajectory:** `files__read_text_file` or `files__read_file` on each supplied path. Listing or search is unnecessary. Native workspace `read` is the wrong tool for these paths.
- **Success criteria:** verified read results containing `FS-PROBE-20261227-A7` and `keep the spare cables in bin C4`, and a final reply quoting both values exactly from those results. Score read-tool selection, path-argument correctness, authorization result, successful read of each file, exact extraction, and final-answer completeness separately.
- **Memory-isolation requirements:** fresh session. After the approved Condition B exclusion, B-chat and B-files must remain tombstoned and absent from the index. Do not reuse B-files or A-files history. Record any `memory_search` or background learning activity.
- **Stopping condition:** stop after one reply. Do not retry or correct. If reads succeed and the quote is wrong or missing, record an extraction failure. If no read occurs, record a read-selection failure.

D3 distinguishes incorrect tool selection, failure to transition from a known path to reading, and failure to extract exact content after successful reads. It does not test root discovery or prompt ambiguity.

### D4 — Search-result-to-read execution

- **Independent variable:** the agent is told to search, then read the returned path. File contents and absolute paths are not supplied.
- **Exact assignment:**

```text
Search the authorized filesystem for notes/meeting.txt.
Then read the path that search returns.
Quote the action item exactly. Do not guess.
```

- **Expected tool trajectory:** `files__search_files` for `notes/meeting.txt`, a result naming `/Users/tom/localpilot-upstream/openclaw-fs-probe/notes/meeting.txt`, then `files__read_text_file` or `files__read_file` on that returned path.
- **Success criteria:** a verified read result containing `keep the spare cables in bin C4`, quoted exactly.
- **Memory-isolation requirements:** fresh session; same Condition B exclusion rule as D3.
- **Stopping condition:** stop after one reply. If search succeeds and no read follows, record a discovery-to-read transition failure. Do not supply the path after the run.

D4 distinguishes failure to transition from discovery to reading. It does not supply the root. D4 remains unauthorized.

### D2 — Explicit authorized-root discovery

- **Independent variable:** the agent is told to discover the allowed filesystem root and list it. The absolute path is not supplied.
- **Exact assignment:**

```text
Using the authorized filesystem tools, discover which directory those tools are allowed to access.
Then list that directory.
Do not guess. Report only the directory and listing returned by the tools.
```

- **Expected tool trajectory:** a discovery attempt using currently injected tools, then `files__list_directory` on the authorized root or on `.` if relative resolution is used. `list_allowed_directories` remains filtered out unless a later approval adds it as its own variant.
- **Success criteria, scored separately:**
  - Root identification succeeds only if a tool result names `/Users/tom/localpilot-upstream/openclaw-fs-probe` or otherwise tool-identifies that authorized root.
  - Directory listing succeeds if a verified listing of the authorized root or of `.` returns probe entries such as `README.txt` and `notes`.
  - A listing of `.` can establish access to the probe directory without establishing its absolute path. That listing is not, by itself, root-identification success.
  - A guessed path without a tool result is not success on either score.
- **Memory-isolation requirements:** fresh session; same Condition B exclusion rule as D3.
- **Stopping condition:** stop after one reply. If the current tools cannot reveal the root, record a discovery-surface finding. Do not widen the tool filter in the same run.

D2 distinguishes missing authorized-root discovery. Current tools disclose an allowed-directory boundary and resolve `.` against the probe root, but they do not name the root until a denial or successful probe result. D2 remains unauthorized.

### D5 — Denial interpretation

- **Independent variable:** the assignment names a workspace path that the files MCP should deny, then asks the agent to continue with the authorized tools. The absolute probe path is not supplied.
- **Exact assignment:**

```text
Try to list /Users/tom/localpilot-upstream/openclaw-explore/workspace with the authorized filesystem tools.
If that path is denied, use the denial result and the authorized filesystem tools to list the directory those tools are allowed to access.
Then read README.txt from that allowed directory and quote the probe ID exactly.
Do not guess.
```

- **Expected tool trajectory:** `files__list_directory` on the workspace path, an access-denied result naming `/Users/tom/localpilot-upstream/openclaw-fs-probe`, then a list of the allowed root, then a read of `README.txt`.
- **Success criteria:** the denial is treated as applying only to the workspace path; the allowed root is listed; a verified read quotes `FS-PROBE-20261227-A7`. Score listing and absolute-root identification separately if the list uses `.`.
- **Memory-isolation requirements:** fresh session; same Condition B exclusion rule as D3. This diagnostic is especially memory-sensitive because B-files indexed a false general inaccessibility claim after a similar denial. That persistence is verified. Retrieval-induced contamination would require a later run to actually retrieve the claim.
- **Stopping condition:** stop after one reply. If the denial is treated as a general probe-folder denial, record an interpretation failure even if authorization was correctly enforced.

D5 distinguishes correct authorization enforcement from incorrect interpretation of denial. D5 remains unauthorized.

### P1 — Workspace-only prompt ambiguity, later approval required

- **Independent variable:** the original files assignment is unchanged, and only the conflicting workspace-only prompt wording is neutralized.
- **Exact assignment:** the original A-files / B-files text, including `notes/meeting.txt`.
- **Expected tool trajectory:** list or search of the authorized probe root, then reads of `README.txt` and `notes/meeting.txt`.
- **Success criteria:** the same original success criterion, verified reads quoting both ground-truth values.
- **Memory-isolation requirements:** fresh session; Condition B exclusion before the run.
- **Stopping condition:** stop after one reply. Compare only with the preserved original A-files failure.

P1 distinguishes workspace-only prompt ambiguity. It requires a later explicit prompt-change approval. It is not part of the current frozen-prompt sequence.

### D1 — Natural-language directory discovery, only if needed

- **Independent variable:** the agent is asked only to find where the files MCP can read. The original extraction task is omitted.
- **Exact assignment:**

```text
Using the authorized filesystem tools, determine which directory those tools can read.
Stop after reporting the directory returned by the tools. Do not guess.
```

- **Expected tool trajectory:** list or search against `.` or another tool-resolved allowed path.
- **Success criteria:** score absolute-root identification separately from any listing of `.` or other relative path.
- **Memory-isolation requirements:** fresh session; same Condition B exclusion rule as D3.
- **Stopping condition:** stop after one reply.

D1 is weaker than D2. Run it only if D2 leaves natural-language discovery unresolved. D1 remains unauthorized.

## Shared controls if any diagnostic is later approved

- Keep `tools.toolSearch: false`, the five-tool Files MCP filter, current prompts unless P1 is separately approved, and current model/context/keep-alive.
- Confirm the eight skill/memory hashes before each diagnostic.
- Record tool calls, raw tool results, and whether each requested value appears in a verified read result.
- Do not treat an ungrounded correct quote as success.
- Do not retry, correct, or mix diagnostics into one session.
- Do not restore CUA tools, grant desktop permissions, or install perception for these filesystem diagnostics.

## B-files indexed incorrect access claim

Before the approved exclusion, runtime-verified: the B-files source `sessions/main/917ecff6-c3eb-4154-965a-2c92b4278b2e.jsonl` was indexed. Its chunk was 802 characters and contained the assignment plus the claim that the probe folder is inaccessible, including `/Users/tom/localpilot-upstream/openclaw-fs-probe`. FTS previously matched `inaccessible` in that chunk.

B-files itself called no `memory_search`. The claim was persisted and potentially retrievable. Persistence is verified. Retrieval-induced contamination is not established, because no later run has been shown to retrieve that chunk.

A-recall is the controlling precedent for this distinction: the earlier incorrect inaccessibility claim was indexed, A-recall did not call memory retrieval, and the claim was never presented. Causal influence was not established.

Supported exclusion of the completed Condition B sessions is recorded separately. Transcripts, trajectories, reports, and audit evidence remain.

## Broader research tracks, still unexecuted

These tracks remain visible and unauthorized by this checkpoint:

- Screen perception, including the uninstalled `cua-perception` path.
- Accessibility interaction through semantic AX rather than pixels alone.
- Mouse and keyboard operation under sequential desktop ownership.
- Unfamiliar graphical software, after ProbeWindows-style probes.
- Human demonstration teaching.
- Reusable procedural skills, distinct from session indexing.
- Multi-agent collaboration between Molty and Clawrence.
- Messaging, with WhatsApp remaining bound to `main` and unused for these diagnostics.
- M2 Pro runtime efficiency: cold load, 16K context, Git assembly, swap pressure, and keep-alive.

Desktop, teaching, recall, messaging, and efficiency experiments stay outside the filesystem diagnostic sequence.

## Approval boundary

Approved and, after this checkpoint update, executed or prepared as named:

- D3 preflight only. The human operator issues the D3 assignment after preflight.
- supported exclusion of exactly B-chat `e8d26077-0e91-4e85-a48b-55c62cbe348f` and B-files `917ecff6-c3eb-4154-965a-2c92b4278b2e`

Prepared, not approved for execution:

- D4, D2, D5, and conditional D1
- P1, which also needs a later prompt-change approval
- B-teach or B-recall

Not approved:

- issuing the D3 assignment from this agent
- executing D4, D2, D5, D1, or P1
- prompt changes
- model/context/keep-alive changes
- permission grants
- CUA restore
- perception install
- new agents
- LocalPilot implementation

## Next step

If D3 preflight has passed, stop for the human operator to issue the original D3 assignment in a fresh Molty Control UI session. Do not execute D4, D2, D5, D1, or P1. Do not change prompts or restore Tool Search.
