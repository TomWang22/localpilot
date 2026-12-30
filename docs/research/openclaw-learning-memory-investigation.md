# OpenClaw learning and memory investigation

**Phase:** 0B.4 source, installed-release, and documentation research.  
**Pinned target:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Runtime in this phase:** none. Skill Workshop, memory writes, and restart-retention tests were not executed.  
**Classifications:** 1 documentation, 2 source, 3 installed availability, 4 runtime, 5 end-to-end, 6 failed, 7 blocked, 8 not investigated.

## Conclusion

OpenClaw has a documented learning system. It stores reusable task guidance as Markdown skill files and stores facts and preferences in memory files. That is procedural instruction retrieval. It is not foundation-model training.

Inspected Skill Workshop, self-learning, and skills docs describe learning from conversation, named files, URLs, and human corrections. They do not describe recording a GUI demonstration and compiling it into a validated executable procedure.

Default self-learning mode is `auto`. Changes apply immediately and can be undone. Approval before a learned change requires `propose` mode.

## Skill files

`docs/tools/skills.md` defines a skill as a directory with `SKILL.md`: YAML frontmatter plus Markdown instructions that teach the agent how and when to use tools. Classification: 1.

`skills_read` loads a skill. A `read` grant also permits `skills_read` unless `skills_read` is denied. Classification: 1. Phase 0B.3 already used that interaction when isolating a workspace `read`.

Human-authored skills and Workshop learned skills are different stores. Classification: 1.

## Skill Workshop

Installed package contains `dist/extensions/skill-workshop`. Manifest: `enabledByDefault: true`, tools contract `skill_workshop`. Classification: 2 and 3.

Pinned `docs/tools/skill-workshop.md`:

- Learned skills belong to one agent.
- The agent can save a lesson after hard multi-step work and patch a skill that misled it.
- Background review can save lessons after enough work.
- `/learn` asks the agent to learn now.
- Control UI “Learn from history” reviews earlier conversations.
- Unused skills can be archived after 30 days.
- A daily skill diet can shorten an oversized skill.

Classification: 1.

Documented `skill_workshop` actions: `list`, `view`, `create`, `patch`, `write_file`, `remove_file`, `archive`, `restore`, `draft`, `discard`. Classification: 1 and 2.

Files live under `<agentDir>/workshop-skills/<name>/`. Previous versions are saved under `.archive/`. Docs keep the newest 10 versions. Classification: 1.

Users can inspect and restore skills through Control UI, CLI, and Gateway methods. Classification: 1. Runtime inspection 8.

## Self-learning and approval

`docs/tools/self-learning.md` says self-learning is on by default:

```text
plugins.entries.skill-workshop.config.autonomous.mode: "auto"
```

Classification: 1.

| Mode | Documented behavior |
| --- | --- |
| `auto` | Background review applies changes. Cleanup and diet run |
| `propose` | Review saves drafts for human apply or discard |
| `off` | Background review, cleanup, and diet stop |

In every mode, the agent can still change skills when asked, through `/learn`, or in a Learn from history session. Classification: 1.

A background review is due after 10 model calls, then waits for idle time. Restarting the Gateway restarts the count. Classification: 1.

Source confirms the same defaults: `extensions/skill-workshop/src/config.ts` falls back to `"auto"`; `EXPERIENCE_REVIEW_ITERATION_THRESHOLD = 10`; background review tools are limited to `skill_workshop`; `MAX_VERSIONS_PER_SKILL = 10`. Classification: 2.

LocalPilot requirement for approval before learned behavior changes is only partly met by the default configuration. `propose` mode is the documented approval path. Runtime behavior 8.

## Learning from instructions, demonstrations, and corrections

| Input | Documented OpenClaw path | Classification | LocalPilot distinction |
| --- | --- | --- | --- |
| Natural-language instruction | Human writes `SKILL.md`, or `/learn` with notes and paths | 1 | Instruction learning |
| Conversation correction | Agent patches a learned skill that misled it | 1 | Text correction, runtime 8 |
| Named documents | `/learn docs/runbook.md` | 1 | Document-to-skill, runtime 8 |
| GUI demonstration | No recorder, trajectory-to-skill compiler, or demonstration store found | 2 absence | LocalPilot PR-011 remains unmet by inspected evidence |
| CUA recording / trajectory replay | Computer-use docs list recording actions | 1 | Recording is not documented as demonstration learning |
| `/export-trajectory` | Debug bundle of a session | 1 | Support artifact, not a learned procedure |

Phase 0A `docs/research/workflow-learning-survey.md` already treated Skill Workshop as instruction persistence. This phase rechecked pinned `v2026.12.21` docs and still found no demonstration-to-procedure pipeline.

## Memory

`docs/concepts/memory.md`: the model remembers what is saved to disk.

| File | Role | Classification |
| --- | --- | --- |
| `USER.md` | Preferences and profile directives | 1 |
| `MEMORY.md` | Long-term facts and decisions | 1 |
| `memory/YYYY-MM-DD.md` | Daily notes, searchable | 1 |

Installed `memory-core` is present. Classification: 3. `memory_search` and `memory_get` remain direct tools for local Ollama according to Tool Search docs. Classification: 1.

Conversation persistence uses agent SQLite stores documented in `docs/concepts/session.md`. Classification: 1 and 2. Phase 0B.2 recorded that a session identifier persisted across Gateway restart. Useful content recall through OpenClaw was poor on `llama3.2:1b`. Classification: 4 for persistence machinery; recall quality failed that earlier test.

Knowledge plugin docs say OCR, transcription, embeddings, and semantic search are not implemented. Original files are retained. Classification: 1. Installed `knowledge` plugin directory is present. Classification: 3.

`docs/plugins/knowledge.md` says Knowledge stays off until selected as the memory provider. `docs/tools/plugin.md` says omitting `plugins.slots.memory` uses implicit `memory-core`. `docs/plugins/memory-wiki.md` instructs `openclaw plugins enable memory-wiki`. Classification: 1.

Active-memory and memory-wiki plugins are present in the installed dist. Classification: 3. Runtime 8.

## Restart, portability, and versioning

Learned skills are files. They should survive Gateway restart if the state directory is preserved. Classification: 1. Runtime 8.

Learned skills belong to one agent and bypass ordinary skill allowlists. Portability to another agent or product is a file-copy question, not a documented multi-agent share. Classification: 1.

Version restore is documented. Classification: 1. Runtime 8.

Session restart recovery resumes interrupted work with a system continue input. That restores conversation state. It does not by itself prove skill reuse quality. Classification: 1.

Pinned docs disagree on sub-agent restart. `docs/gateway/restart-recovery.md` says a running sub-agent resumes itself after graceful shutdown or a crash. `docs/tools/subagents/operations.md` says that after a crash or `SIGKILL`, a running child is not resumed. Runtime recovery remains 8.

## Orchestration findings that affect learning

Phase 0B.3 showed that default Tool Search exposure made small local models unreliable. A learning review is itself a model run that can change skills. On the current 1B/3B models, autonomous skill writes would inherit that reliability problem. Classification: 4 for the 0B.3 orchestration failure; 8 for Skill Workshop on those models.

Background reviews send conversation content to the configured model provider. A local provider keeps that content local. A cloud provider does not. Classification: 1.

## Training distinction

Skill Workshop writes instructions. Memory writes notes. Neither path updates model weights. Classification: 1 and 2.

LocalPilot procedural learning, supervised practice, and independent verification remain separate product requirements.

## Unresolved questions

- On the pinned package, does `/learn` with `llama3.2:3b` write a usable skill?
- Does a human correction survive Gateway restart and change later behavior on a new input?
- Can a user inspect and edit the learned skill without using the CLI?
- Does default `auto` mode write skills during ordinary office work without a clear notice?
- Is there any undocumented demonstration path in the macOS app that the docs omit?
