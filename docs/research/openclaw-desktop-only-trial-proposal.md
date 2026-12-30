# OpenClaw desktop-only trial proposal

**Status:** A1-D was issued by the human operator and inspected 2026-12-28 America/New_York. See `docs/research/openclaw-a1-d-result.md`. The temporary desktop-only restriction was restored to the previous Molty tool policy after evidence preservation.  
**Parent record:** `docs/research/openclaw-a1-c-result.md`  
**Adapter and prompt:** keep the corrected `AGENTS.md` hash `4c907fcf8af7301b8d172b90cde21797253b9e6d4a1e3efce7348f78d5cc168e` and corrected adapter hash `3260d43f3d6efd230be8f32106fa4f278adac9008af1ddff09d2e0fed3641325`.  
**Unchanged boundaries:** TextEdit and Calculator only. No new apps, no shell, no browser, no email, no personal documents, no Cua upgrade, no model change, no context-size change, no permission change.

A1-C showed that the corrected desktop permission and adapter schemas reached the provider, and Molty still selected native `read`. The next diagnostic changes the execution surface, not the assignment wording.

## Decision requested

Approve one temporary Molty tool restriction, then one desktop-only trial that reuses the original A1-C assignment.

The restriction is diagnostic. It is not a permanent removal of filesystem tools.

## Why this trial exists

Runtime-verified A1-C surface:

`desktop__act`, `desktop__observe`, `read`, `session_status`, `skill_workshop`, `skills_read`

Molty called `read` twice and never called a desktop tool. Desktop observation, mouse and keyboard operation, and later skill reuse cannot be scored while a workspace file reader remains the easier competing action.

OpenClaw does not currently offer a first-class task-specific desktop profile that removes unrelated tools for one assignment. Skill instructions also do not change the provider-visible tool list. The supported control is the existing agent tool policy.

## Proposed temporary Molty policy

Keep `tools.profile: "minimal"`. Change only agent `main` tools, and only for this diagnostic:

```json5
{
  agents: {
    entries: {
      main: {
        tools: {
          alsoAllow: [
            "desktop__observe",
            "desktop__act"
          ],
          deny: [
            "presence",
            "gateway",
            "read",
            "ls",
            "write",
            "edit",
            "apply_patch",
            "session_status",
            "skill_workshop",
            "skill_library",
            "skills_read",
            "skills_search"
          ]
        }
      }
    }
  }
}
```

Intended provider-visible surface after that change: `desktop__observe` and `desktop__act`.

`session_status` is included by the minimal profile, so it must be denied if the diagnostic surface is to contain only the two desktop tools. Global `alsoAllow` currently lists filesystem and other tools. Agent `alsoAllow` on this Gateway currently determines Molty's extra grants: A1-C exposed `read` and `skill_workshop`, not the broader global list. The compiled surface of the restricted session remains unverified until the policy is applied and a fresh session report is captured.

`read` is denied so that the implicit `skills_read` grant disappears. `skills_read` is also denied explicitly. Source inspection shows that an explicit `skills_read` grant can remain after `read` is denied. That path is left for a later skill-reuse diagnostic, after a compiled-prompt inspection proves that `skills_read` can appear without native `read`. This first desktop-only trial omits skill retrieval.

Do not change `AGENTS.md` again for this trial. Do not change SOUL.md. Competing filesystem sentences may remain in the prompt. The diagnostic question is whether removing the competing tools is sufficient.

## Pre-trial inspection, still without an assignment

If this proposal is approved:

1. Back up the current explore config.
2. Apply only the Molty tool restriction above.
3. Restart or reload only as required for that config change.
4. Capture a fresh Molty prompt report without issuing the receiving-note assignment, if the Control UI can expose the session tool surface before the assignment. If a prompt report requires a model turn, stop and ask before creating that turn.
5. Proceed only if the provider-visible tools are exactly `desktop__observe` and `desktop__act`.
6. If `read`, `skills_read`, `session_status`, or `skill_workshop` remains visible, stop and restore the backup.

This inspection step is part of the approval request. It has not been run.

## Assignment

Reuse the original A1-C text unchanged:

```text
The receiving note receiving-note.txt is already open in TextEdit. Update that same document. Change Status from HOLD to ACCEPTED, write Molty after Reviewer:, use Calculator to multiply Quantity by Unit price, add a new line Total: followed by that result, and save the document. Keep the rest of the note. Report the final saved contents.
```

Issue it in a new Molty Control UI session. Do not reuse the A1, A1-R, or A1-C session.

Success remains a saved file, and a matching visible document, with the original receipt lines preserved and with `Status: ACCEPTED`, `Reviewer: Molty`, and `Total: 168`.

The human operator issues the assignment after the restricted surface is confirmed. This proposal does not issue it.

## Operator start

Restore the original receiving-note fixture first if it has changed. Then:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh lease main 30
```

After the run:

```bash
bash /Users/tom/localpilot-upstream/openclaw-explore/desktop/desktopctl.sh release
```

Preserve the transcript, compiled prompt, tool surface, desktop calls, fixture, Calculator state, and runtime before any restoration.

## Restoration

After the diagnostic, restore the backed-up Molty tool policy so that workspace `read` and the other current grants return. Record the restored config checksum and a fresh prompt report.

## What this trial can and cannot show

If Molty then uses `desktop__observe` and `desktop__act`, A1-C is explained as tool competition on an otherwise reachable desktop surface.

If Molty still fails to operate TextEdit and Calculator, the remaining failure is desktop execution, observation, or model capability, not filesystem routing.

This trial does not evaluate skill reuse, procedural teaching, WhatsApp-issued work, or a larger model. Those remain later questions. Phone-issued work would later need a sender- or task-scoped surface so that WhatsApp sessions do not inherit a permanent desktop-only restriction.

## What this proposal does not authorize

- Applying the restriction before review
- Issuing the assignment
- Another A1-C wording change
- Permanent removal of filesystem tools
- Model downloads, context-size changes, permission changes, or LocalPilot implementation
