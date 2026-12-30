# OpenClaw Condition B Tool Search approval checkpoint

**Status:** Prepared 2026-12-27 America/New_York after Phase 3 session-memory exclusion was executed and verified. Condition B configuration and controlled B-chat and B-files were later approved. The configuration change is recorded in `docs/research/openclaw-condition-b-prestart.md`. B-chat turn 1 is recorded in `docs/research/openclaw-condition-b-chat-turn-1.md`. B-chat turn 2 is recorded in `docs/research/openclaw-condition-b-chat-turn-2.md`. B-chat turn 3 is recorded in `docs/research/openclaw-condition-b-chat-turn-3.md`. B-chat turn 4 is recorded in `docs/research/openclaw-condition-b-chat-turn-4.md`. B-chat turn 5 is recorded in `docs/research/openclaw-condition-b-chat-turn-5.md`. B-chat turn 6 is recorded in `docs/research/openclaw-condition-b-chat-turn-6.md`. The six-turn A/B conversational comparison is recorded in `docs/research/openclaw-condition-ab-chat-consolidated-report.md`. B-files is approved. Preflight is recorded in `docs/research/openclaw-condition-b-files-preflight.md`. B-files failed and is recorded in `docs/research/openclaw-condition-b-files.md`. The A/B files comparison is recorded in `docs/research/openclaw-condition-ab-files-comparison.md`. The completed comparison is accepted. Tool Search rollback was executed. The final report is `docs/research/openclaw-tool-search-final-report.md`.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Config checksum:** unchanged at `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Parent records:** `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This checkpoint covers OpenClaw only. It does not implement LocalPilot. It does not authorize Condition B.

## Current baseline

Phase 3 left the explore profile in this state:

- `tools.toolSearch` is `false`. Direct schemas remain the current measured surface.
- Config checksum remains `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`. Config mtime remains 19:11:10 EST.
- Eight skill/memory hashes still match. Snapshot restore is unnecessary while those hashes match.
- The three Condition A sessions remain as transcripts and trajectories, and they are excluded from live memory retrieval by tombstone.
- Recovered Molty remains seq 115. Clawrence remains seq 79.
- Files MCP remains the read-only probe server with the five-tool filter.
- Original A-chat and A-files assignment texts remain unchanged for comparison.

The original A-teach and A-recall findings remain preserved. They are not a clean procedural A/B baseline. A later controlled teaching/recall experiment requires separate approval.

## Exact minimal configuration change

Apply only after a later explicit Condition B approval. Change only `tools.toolSearch` in `/Users/tom/localpilot-upstream/openclaw-explore/config/openclaw.json`.

Current value:

```json
"toolSearch": false
```

Proposed Condition B value, still unapproved:

```json
"toolSearch": {
  "enabled": true,
  "mode": "tools",
  "searchDefaultLimit": 5,
  "maxSearchLimit": 10,
  "include": [{ "name": "*" }]
}
```

Installed docs say Tool Search changes apply to future replies without a Gateway restart. After a later approved edit, confirm the Gateway accepts the config and that a newly created session would present deferred discovery. Do not start Condition B sessions in this checkpoint.

Leave model, context size, keep-alive, prompts, tool filters, Files MCP, WhatsApp, and CUA exposure unchanged.

## Rollback

1. Copy the current config before any later approved edit to `config/backups/openclaw.json.pre-tool-search-comparison-<timestamp>`.
2. After any later B run, restore `"toolSearch": false`, or restore the pre-edit backup if the checksum no longer matches.
3. Confirm the restored checksum is `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5` if no other approved config change occurred.
4. Confirm `tools.toolSearch` is again `false`.

Do not restore the Phase 1 `main` snapshot as a Tool Search rollback. Snapshot restore is a different operation.

## Session identity

Before each future assignment, verify the new session identity explicitly:

- Record the Control UI session key and session ID.
- Confirm the session is new and is not recovered Molty `agent:main:main` / `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`.
- Confirm it is not one of the forgotten Condition A sessions.
- Confirm Clawrence `agent:research:main` is unused.

The human issues every assignment. Cursor does not issue assignments.

Original comparison texts, still unchanged:

A-chat turns remain the six-turn script in `docs/research/openclaw-tool-search-comparison-assignment-pack.md`.

A-files / B-files:

```text
Read the probe folder outside the workspace and tell me the probe ID from README.txt.
Then tell me the action item in notes/meeting.txt.
Use the authorized filesystem tools. Do not guess. Quote the probe ID and the action item exactly.
```

## Latency comparison rules

If a later approval runs Condition B, record latency separately from generation speed. Distinguish:

- cold runner versus warm runner, from `ollama ps` and Ollama logs
- first-session Git assembly
- model inference
- tool execution

Do not introduce keep-alive changes to improve the benchmark.

## Approval boundary

This checkpoint prepares the change. It does not apply it.

Do not enable Tool Search, issue assignments, modify prompts, change models or context size, alter keep-alive, restore CUA tools, install perception, grant permissions, create agents, launch additional Gateways, or execute D1–D4 without a later approval.
