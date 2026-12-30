# OpenClaw Condition B pre-start

**Status:** Recorded 2026-12-27 America/New_York after Phase 3 was accepted and Condition B configuration plus controlled B-chat and B-files were approved. Tool Search is enabled. B-chat turn 1 is recorded in `docs/research/openclaw-condition-b-chat-turn-1.md`. B-chat turn 2 is recorded in `docs/research/openclaw-condition-b-chat-turn-2.md`. B-chat turn 3 is recorded in `docs/research/openclaw-condition-b-chat-turn-3.md`. B-chat turn 4 is recorded in `docs/research/openclaw-condition-b-chat-turn-4.md`. B-chat turn 5 is recorded in `docs/research/openclaw-condition-b-chat-turn-5.md`. B-chat turn 6 is recorded in `docs/research/openclaw-condition-b-chat-turn-6.md`. The six-turn A/B conversational comparison is recorded in `docs/research/openclaw-condition-ab-chat-consolidated-report.md`. B-files is approved. Preflight is recorded in `docs/research/openclaw-condition-b-files-preflight.md`. B-files failed and is recorded in `docs/research/openclaw-condition-b-files.md`. The A/B files comparison is recorded in `docs/research/openclaw-condition-ab-files-comparison.md`. The completed comparison is accepted. Tool Search rollback was executed and restored checksum `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`. The final report is `docs/research/openclaw-tool-search-final-report.md`. B-teach and B-recall remain unauthorized.  
**Target:** OpenClaw `2026.12.21` (`65b513a`), research clone `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Explore profile:** `/Users/tom/localpilot-upstream/openclaw-explore`, Gateway `127.0.0.1:18792`, PID 26240.  
**Condition A config checksum:** `a6e979a0b861f0187d8c055b3453aea5b0060cfcefaa7968db8acbd4c62bb2a5`  
**Condition B config checksum:** `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`  
**Pre-edit backup:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/openclaw.json.pre-tool-search-comparison-20261227T215708`  
**Operator logs:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/condition-b-20261227-logs`  
**Parent records:** `docs/research/openclaw-condition-a-phase3-session-memory-exclusion.md`, `docs/research/openclaw-condition-b-tool-search-checkpoint.md`, `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This record covers OpenClaw only. It does not implement LocalPilot. The human operator issues every assignment.

## Evidence labels

- **Runtime-verified:** hashes, sqlite inspection, Gateway status, hot-reload logs, `config get`, WhatsApp status, and process listings executed on this Mac.
- **Documented:** installed OpenClaw Tool Search docs.
- **Unverified:** runtime prompt contents, injected tool names, and schema sizes for a Condition B session. No B assignment has run.

## 1. Baseline before the config change

Checked at 21:56:39 EST with Gateway PID 26240.

| Check | Observed |
| --- | --- |
| Tombstones | exactly `4d5bad4b-3d38-4839-949a-7bc654a40510`, `ac09d765-4625-4157-b8d4-bf50db4fb86c`, `653e22d7-eceb-4888-8c14-f302042c7eed` |
| Condition A sources/chunks | absent |
| Live search `brief` / `probe` | `{"results":[]}` |
| Eight skill/memory hashes | all match |
| Invoice skill | `invoice-processing` remains the only workshop skill |
| Recovered Molty | seq 115, still indexed |
| Clawrence | seq 79, research index 2/20, tombstones 0 |
| WhatsApp | linked, connected, ready, healthy; binding `whatsapp` `accountId: *` to `main` |
| Sessions | 13 `main` sessions and Clawrence, all `done` |
| Audit max | 306; latest finished run is the earlier A-recall internal-session-effects run |
| Config checksum | matched the recorded Condition A checksum |
| `tools.toolSearch` | `false` |

Host measurements at 21:56:39 EST:

| Item | Observed |
| --- | --- |
| Gateway RSS | PID 26240, 1159872 KB |
| Memory free percentage | 75% |
| Pages free | 14844 |
| Swap | 4096.00M total, 2615.19M used |
| Ollama | PID 12284, RSS 58880 KB; `/api/ps` `{"models":[]}` |
| Files MCP processes | none present at idle |
| `cua-driver` process | none |

No snapshot was restored.

## 2. Configuration change

Backup created first. Backup checksum matches the Condition A checksum.

Only `tools.toolSearch` was changed, from `false` to:

```json
{
  "enabled": true,
  "mode": "tools",
  "searchDefaultLimit": 5,
  "maxSearchLimit": 10,
  "include": [{ "name": "*" }]
}
```

Structural comparison after the edit found every other config field unchanged. Live checksum is now `bbdc7d1dd493d791bac6e5035913d0c82742832c2084c34c5a42ff6ef63f2abe`. Config mtime is 21:57:08 EST.

Gateway logs at 21:57:09 EST:

- `config change detected; evaluating reload (tools.toolSearch)`
- `config hot reload applied (tools.toolSearch)`
- `config source revision 1 accepted (file)`

`openclaw config get tools.toolSearch --json` returned the approved object. Gateway status reports the config valid. PID remained 26240. The Gateway was not restarted. WhatsApp remained linked, connected, ready, and healthy. Model, context size, keep-alive, prompts, tool permissions, Files MCP filter, and routing were left unchanged.

## 3. Configuration enablement versus runtime deferral

Hot reload proves the Gateway accepted the new setting. It does not prove what a later B-chat prompt will inject.

Documented Tool Search behavior that must be checked against the stored B prompt, and not assumed:

- Include `{ "name": "*" }` selects tools to defer. Direct-only tools, core coding primitives, and policy-required tools can remain direct.
- Local Ollama runs also keep `web_search`, `web_fetch`, `memory_search`, and `memory_get` direct when those tools are allowed.
- In `tools` mode, MCP tools stay fully injected when they need at most 8,192 bytes together. Condition A recorded the five Files MCP schemas as 5,013 bytes together, so those five tools may remain directly injected.
- Discovery controls, if Tool Search engages, are `tool_search`, `tool_describe`, and `dispatch_action`.

Condition A direct injection, for later comparison: 20 tools, report `schemaChars` 10107, compiled schema JSON 22,578 characters, system prompt about 13,575 characters. `tool_search`, `tool_describe`, and `dispatch_action` were absent. Files schemas were injected directly.

B-chat turn 1 later ran in a fresh session. Runtime deferral, schema size, directory overhead, and Files MCP presentation are recorded in `docs/research/openclaw-condition-b-chat-turn-1.md`. B-chat turn 2 continued in that same session and is recorded in `docs/research/openclaw-condition-b-chat-turn-2.md`. B-chat turn 3 is recorded in `docs/research/openclaw-condition-b-chat-turn-3.md`. B-chat turn 4 is recorded in `docs/research/openclaw-condition-b-chat-turn-4.md`. B-chat turn 5 is recorded in `docs/research/openclaw-condition-b-chat-turn-5.md`. B-chat turn 6 is recorded in `docs/research/openclaw-condition-b-chat-turn-6.md`.

## 4. B-chat session rule

Create a new Molty Control UI session. Do not reuse:

- recovered Molty `agent:main:main` / `ab4fc4c3-de51-4d23-a4c2-9e2f4f6d38a1`
- A-chat `agent:main:dashboard:fcec694f-1dfe-4958-8c20-3e775afde285` / `4d5bad4b-3d38-4839-949a-7bc654a40510`
- A-files/A-teach `agent:main:dashboard:df7a9bd3-4a30-4be9-a536-06b88d43558b` / `ac09d765-4625-4157-b8d4-bf50db4fb86c`
- A-recall `agent:main:dashboard:90e32470-2463-489d-952b-3bffa3a5d427` / `653e22d7-eceb-4888-8c14-f302042c7eed`
- any other existing dashboard or explicit session
- Clawrence `agent:research:main`

Use that one new session for all six B-chat turns. Keep WhatsApp quiet.

Turn 1 text, unchanged:

```text
Hey. How's it going?
```

## 5. Authorization boundary

Approved: Tool Search configuration, B-chat, B-files, inspection, documentation, and later rollback to `tools.toolSearch: false`.

Not approved: B-teach, B-recall, D1–D4, prompt changes, extra filesystem tools, CUA restore, perception install, desktop permissions, model downloads, context-size change, keep-alive change, new agents, or additional Gateways.
