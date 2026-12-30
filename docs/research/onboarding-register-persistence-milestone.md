# Onboarding-register persistence milestone

**Status:** Accepted 2026-12-28 America/New_York as a successful procedural persistence milestone. Molty's final teaching-session reply is classified as an incorrect failure report. The retrieval evaluation has not started.  
**Approval lineage:** `docs/research/onboarding-register-approval.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/onboarding-register-20261228/persistence-milestone/`  
**Primary model:** standing `ollama/qwen3:4b-instruct`  
**LocalPilot controller:** preserved

This record separates independent Workshop verification from Molty's later prose. Model text is not treated as proof of persistence success or failure.

## Accepted classification

Runtime-verified:

- Skill Workshop `create` for `onboarding-register` succeeded on the recovery turn.
- The persisted file is `/Users/tom/localpilot-upstream/openclaw-explore/state/agents/main/agent/workshop-skills/onboarding-register/SKILL.md`.
- SHA-256 `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`, 2482 bytes.
- Workshop list shows both `invoice-processing` and `onboarding-register`.
- `invoice-processing` remains `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7`.
- Workbook hashes remain `edb4e8c6960b83c4f6140d8ec947e312b293ed1363963d033007343e69618fa7` and `c8ee7743118a9b30c9f9fe97766092568642e528d8e55faee1a54fe0b2f3d1a8`.

Molty transcript seq 89 received the Workshop result `Created "onboarding-register"`. Seq 91 then named the wrong persistence location, `workspace/.agents/skills/onboarding-register/SKILL.md`. Seq 94 read that workspace path. Seq 95 returned file-not-found. Seq 97 concluded that the skill was not persisted.

That final reply is an incorrect failure report. The failure was verification against the wrong storage location. The Workshop create had already persisted the skill.

## Preserved v1

The live Molty-generated `SKILL.md` is preserved unchanged as v1. It was not rewritten. No duplicate skill was created.

Known v1 deficiencies remain in the preserved text:

- Mapping columns do not match the actual workbook headers. The skill uses `Salary (annual)`, `Compensation Type`, `Payment Frequency`, and `Bonus Target` instead of `salary`, `compensation basis`, `pay frequency`, and `bonus`.
- `source email identifier` and `notes` are omitted.
- The combined-field example still uses `Senior Analyst, Finance`.
- Description length is 182 bytes. The later description patch failed and did not change the file.

Exact v1 copy: `persistence-milestone/onboarding-register.SKILL.md.v1`.

## Teaching archive

The teaching session `agent:main:dashboard:ced764d4-ccfb-4736-91b6-036a306bef38` was archived after evidence capture. Transcript rows remain: 98 events, max seq 97, session id `910c08e2-6940-4880-b819-3afbd5963d7e`.

Archived evidence includes the decoded transcript, tool-call records, Molty's final response, the trajectory log, and Gateway log excerpts.

## Fresh retrieval session

Runtime-verified after close-out:

- Standing context restored: `contextTokens` and `num_ctx` 16384. Loaded model `qwen3:4b-instruct`, one resident instance, `context_length` 16384.
- Fresh session `agent:main:dashboard:9de884ae-71ac-4253-b25d-f3e2b0a9421a`, session id `e45fddf3-23b2-48c2-b2ef-a32c3714bbf3`.
- The fresh transcript contains only the session bootstrap event. It is not a fork of the teaching session.
- `onboarding-register` is listed as a ready Workshop skill and visible to the model.
- Tool surface is read-only: `read` available; `skill_workshop`, `browser`, `write`, and `edit` excluded. `desktop__observe` and `desktop__act` are denied.
- Evaluation inbox remains withheld (`EVAL-001.html` returns 404). Teaching inbox remains on loopback 55607.
- Model unchanged. Permissions were narrowed for retrieval, not expanded.

The retrieval evaluation was later executed in a separate fresh session and is preserved in `docs/research/onboarding-register-retrieval-result.md`.

## Still unrestored teaching infrastructure

This close-out restored context and ended the teaching session. It did not restore the temporary Numbers desktop scope, stop the teaching inbox, or stop the managed browser. Those remain until a later approved restore. The workbook was not changed.
