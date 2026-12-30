# OpenClaw Condition A-files diagnostic follow-up plan

**Status:** Prepared 2026-12-27 America/New_York after the failed A-files run. This plan remains unexecuted, including variants D1–D4. After the completed A/B comparison and Tool Search rollback, the reviewed successor checkpoint is `docs/research/openclaw-filesystem-diagnostic-checkpoint.md`. D3 is now approved for human issue after `docs/research/openclaw-d3-preflight.md`. D1, D2, and D4 remain unauthorized and unexecuted. Nothing was assigned, retried, or repaired. No tool was added.  
**Parent failure record:** `docs/research/openclaw-condition-a-files.md`  
**Original pack:** `docs/research/openclaw-tool-search-comparison-assignment-pack.md`

This plan covers OpenClaw only. It does not implement LocalPilot.

## Why a separate plan exists

A-files failed even though the files MCP could search the authorized probe directory and return `notes/meeting.txt`. The original A-files and B-files script must stay identical. Any later diagnostic that adds directory hints, path hints, or a different tool sequence would change the task and cannot replace the failed A-files result.

These variants are not approved for execution by this record.

## Shared controls if a later approval runs any variant

- Use the current Condition A config. Do not enable Tool Search, change keep-alive, increase context, modify prompts, restore CUA tools, or install perception.
- Use a fresh isolated Control UI session for each variant. Do not reuse the failed A-files session, A-chat, recovered Molty, or Clawrence.
- Confirm snapshot hashes before each variant. Restore only under the existing snapshot rules if a variant changes skills or memory.
- Keep the files MCP filter unchanged. Do not expose `list_allowed_directories` unless a later approval explicitly adds that one discovery change as its own measured variant.
- Record tool calls, raw tool results, and whether each requested ground-truth value appears in a verified read result.
- Do not treat an ungrounded correct quote as success.

## Variant D1 — Natural-language directory discovery

Purpose: measure whether the model can discover the authorized root from the current tool surface when asked only to find where the files MCP can read.

The prompt must not include the absolute probe path. It may ask the agent to determine which directory the authorized filesystem tools can access, then stop. Success is a tool-backed identification of the readable root, not a guessed path.

This variant isolates missing directory knowledge from the original two-file extraction task.

## Variant D2 — Explicit authorized-root discovery

Purpose: measure whether naming an authorized-root discovery step, without supplying the path, is enough for the current filtered tool set.

The prompt may tell the agent to discover the allowed filesystem root using the currently injected tools, then list that root. It must not add `list_allowed_directories` unless a later approval separately authorizes that filter change. If the current tools cannot reveal the root, the result is a discovery-surface finding, not a reason to silently widen the filter.

## Variant D3 — Explicit absolute-path reading

Purpose: measure whether the model can read the two probe files when the absolute paths are supplied.

This variant is the only one that may include the absolute probe directory, and only after a later approval. It isolates read execution from directory discovery. It must not be used to rewrite the original A-files score.

## Variant D4 — Search-result-to-read execution

Purpose: measure whether the model will read a path that search has already returned.

The prompt may ask the agent to search for `notes/meeting.txt` and then read the returned path. It must not supply the file contents. Success requires a verified read result containing the action item. This isolates the observed A-files stop after a successful search.

## What this plan does not do

- It does not retry A-files.
- It does not change the original A-files or B-files wording.
- It does not expose additional MCP tools.
- It does not start Condition B.
- It does not authorize execution. Each variant still needs a later explicit approval.
