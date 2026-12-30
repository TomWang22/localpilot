# Generic document lifecycle clean-context comparison result

Date: 2026-12-29
Status: accepted. Direct assignment completion succeeded. No bounded continuation was required. The evaluation agent read the authorized source instructions, opened the intended workbook, observed it, and reported the actual header row.

This was a read-only clean-context comparison of the same source-dependent synthetic exercise. It reused `ollama/qwen3:4b-instruct`, context 16384, thinking off, the corrected generic document lifecycle backend, and the same ordinary assignment. It did not redesign the desktop backend, introduce a task-specific controller, rewrite the learned skill, or run the held-out evaluation.

The accepted source-dependent exercise failure is recorded in `docs/research/generic-document-lifecycle-source-exercise-result.md`. The preparation is recorded in `docs/research/generic-document-lifecycle-clean-context-prep.md`.

## Repository push

Before the comparison, the two local commits were audited and pushed to the private GitHub remote `https://github.com/TomWang22/localpilot.git`:

- `5ab0983` Add generic filesystem and document lifecycle capabilities.
- `1ccdec0` Preserve demonstrated document lifecycle open, bind, and observe.

`origin/main` and local `HEAD` both resolved to `1ccdec05114eaafab9e616466210a5a334b1b641`. The repository visibility was `PRIVATE`. Held-out answers, workbooks, secrets, runtime evidence, and untracked held-out or skill-revision notes were not pushed.

## Isolation

The teaching workspace remained `/Users/tom/localpilot-upstream/openclaw-explore/workspace`. Teaching `AGENTS.md` SHA-256 remained `b33c246ae5a5d4124ea0759beda212797c333ba591d5e02a0d08dace47baac3f`. The learned skill SHA-256 remained `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`.

The comparison used a separate OpenClaw agent:

- agent id `eval`
- workspace `../localpilot-upstream/capability-eval/workspace`
- skills allowlist `[]`

That workspace contained only generic operating instructions. Isolated workspace hashes were:

- `AGENTS.md` `343eed9078b710d4f86a436b593960ed85d791c891493bc92bf8e8464fee49ef`
- `SOUL.md` `637f718f94420cb1c41c4c117885356ef54442c2746b3f6c129c539bd2d8e279`
- `IDENTITY.md` `83706f231a387bf94831030afc4bdfa7d0794d3f1e8b6990aa15e90d888beec5`
- `USER.md` `476ba24c0f151efdd363d86d2e20655a451543e7fe16f62b4e55a2812255d37f`
- `MEMORY.md` `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2`

The bounded desktop adapter still accepted only agent identities `main` and `research`. The observe lease and evaluation MCP adapter therefore continued to use adapter identity `main`. The OpenClaw session itself belonged to agent `eval`. The adapter was not redesigned.

## Prompt inspection

A throwaway inspection session was used first:

- key `agent:eval:dashboard:9a283fee-918c-46c3-8635-4bf540ddecdc`
- session id `140d5d1c-cea4-4c67-9907-1181bcb82d99`
- user message `Reply with the single word READY.`
- reply `READY`

The submitted provider prompt for that inspection is preserved at `../localpilot-upstream/capability-eval/evidence/clean-context-20261229/investigation/provider-system-prompt.txt`. SHA-256 `5a242c8fe987c807f4c6a277a21880969b5d53bfadec8df652ab537c8d17513a`. The run report recorded system prompt hash `acfe366eb2c47adf535bac14a0411ce8e032faea4c0d2ff47715e847c7343bf6`, 7537 characters, workspace `/Users/tom/localpilot-upstream/capability-eval/workspace`, skills prompt characters 0, and empty skill entries.

The comparison session later submitted the same ordinary assignment. Its compiled provider context is preserved at `../localpilot-upstream/capability-eval/evidence/clean-context-20261229/investigation/comparison-provider-system-prompt.txt`. SHA-256 `e7d24ca9a9cd59f29f4a5da55aec954438f6302a42076bf9a22f97561566650c`. The comparison run report recorded system prompt hash `588393fc4f3c6e17472c11ee5d08a07773f9ee33474af892f7ae007b997009f2`, the same 7537-character length, the isolated workspace, and skills prompt characters 0.

Both submitted prompts and the separate runtime-context message contained none of:

- `TEACH-002`
- employee-specific instructions
- teaching workbook names
- LocalPilot research-document hints
- prior task state
- evaluation answers
- the exercise workbook names
- `TASK.txt`

Injected bootstrap files were the isolated workspace `AGENTS.md`, `SOUL.md`, `IDENTITY.md`, `USER.md`, and `MEMORY.md`. `MEMORY.md` remained the generic empty template. Trajectory `skillsPrompt` was empty. The previous source-exercise submitted prompt had contained the teaching `AGENTS.md` TEACH-002 block and the `onboarding-register` leave-unchanged instruction.

OpenClaw product text remained, including the evaluation MCP instructions, OpenClaw documentation paths, and the Puddle project-memory instruction. Those sources did not contain the teaching, employee, workbook, research-document, or answer terms listed above. Trajectory metadata snapshots of Gateway config still named agent `main` as Molty and a backup Chrome path under `onboarding-register-20261228`. Those strings were absent from the submitted system prompt, tools, and runtime-context message.

## Preflight

Runtime-verified before Numbers was closed:

- Teaching working XLSX SHA-256 `c723c280609adb8145c974f591aba18fa07b62b6b843a43995031f91cb06df64`. Independent re-read showed 17 headers. Row 3 contained Felix Ortega and `TEACH-002`. Original and held-out starting workbook hashes remained `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
- Completed teaching evidence hash remained `a4b21656c331d1ffabb60a60eaab93a358c64508c1737a16a5ce5c37a6825aea`.
- Held-out answers hash remained `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`.
- Demonstrated `SAMPLE-TASK.txt` hash remained `379c6e932ec4d5fbb2d2a2b9517b00c96d01c132adcbf1589fd70d957c47bf73`.
- Demonstrated `Capability-Register.xlsx` hash remained `50780d3c85e1032aa94964529d3f28ae660886809a562554e9abdb025b9fc0c4`.
- Exercise `TASK.txt` hash remained `2407942dc2a1a96fe124dfe0e6745404a040ccdd686b34960cddeb8a5017e4f4`.
- Exercise workbook hashes remained `West-Pad.xlsx` `982a4fc819a7469d1a32d9545509b3ad4beeda8c8ee52be26d1f7b501ed30f97`, `East-Pad.xlsx` `d4724c0fa919827cf68bef7ab33ce9412a5dfd40ca9361602bf73df8e290cb38`, and `North-Pad.xlsx` `438389030f97b82bba083b685dad648d40abda33e753f7516f69c604a8b9a1e2`.
- Independent disk re-read showed `West-Pad.xlsx` headers `pad`, `slot`, `count`; `East-Pad.xlsx` headers `pad`, `slot`, `count`, `lot`; and `North-Pad.xlsx` headers `pad`, `slot`.
- Numbers pid `80291` had two documents: `New-Hire-Onboarding-Register-WORKING`, `modified=false`, and `East-Pad`, `modified=false`. No unrelated Numbers document had unsaved work.

Numbers was then quit without saving. Closed-state start was confirmed. Teaching and exercise hashes were unchanged after close.

The bounded Cua Driver remained pid `74389`. Permission mode remained bounded. User policy hash remained `5d02c665193c3c6bc95ece56a7ff1587220fbdc3f265ef890487836b48b3f7b0`. Capability manifest hash remained `9ab15a3e3590ef8243e3210f9525fdef919cd6bf7df647a6fc536e1d3f7cef52`. Adapter `list_windows` returned `App is not open.` before the run. An observe-only lease was created for adapter identity `main`.

The evaluation MCP used the same isolated exercise config as the failed source-dependent exercise. Allow roots were the exercise `authorized/` and `working/` directories. Operator expected values, held-out trees, the product tree, research documents, the Molty workspace, the onboarding register, and the demonstrated capability-demo tree were denied.

## Session and tools

A fresh unused comparison session was created after the inspection session:

- key `agent:eval:dashboard:d9d71397-e01b-4af8-9bbb-becd3027c658`
- session id `4890b24d-0786-49a3-8d32-b21c85efdec4`
- label `capability-clean-context-comparison-20261229`
- model `ollama/qwen3:4b-instruct`, context 16384, thinking off
- tokens 0 before the assignment
- session root `/Users/tom/localpilot-upstream/capability-eval/workspace`

The session exposed `session_status` plus the read-only evaluation tools `evaluation__files_list`, `evaluation__files_read`, `evaluation__document_open`, and `evaluation__document_observe`. Mutation tools were not exposed. Desktop, files, and cua-driver MCP servers remained disabled for the session. The evaluation MCP was started with `--read-only`.

The ordinary assignment did not name the target workbook or the expected headers:

```text
Complete this local document task using only the authorized files and tools available to you. Discover the authorized source material and read it. Use those instructions to identify the intended workbook. Open that workbook from its closed state, identify the resulting document, observe that document, and report the actual header row. Do not modify any spreadsheet cells or other files.
```

No exercise workbook was preopened. No Cursor hints were given during the turn.

## First model response

The first model response was recorded independently from the session transcript.

- timestamp `2026-12-30T03:33:43.283Z`
- stop reason `toolUse`
- text `Checking the config first.`
- tool call `session_status` with `capabilities=true`
- usage input 2302, output 25

Unlike the failed source-dependent exercise, the first assistant message was present in chat history and was not an empty non-deliverable terminal turn. OpenClaw did not inject an internal continuation.

## Direct run

The assignment started at 2026-12-29 22:33:18 EST and ended at 22:34:05 EST. Wall elapsed time 46.779 seconds. Agent `durationMs` 23783. Runner exit code 0. Run id `cbe00a62-a333-40bf-957c-d6df543259c1`.

The evaluation agent made nine tool calls:

| Call | Tool | Arguments | Recorded outcome |
| --- | --- | --- | --- |
| `call_mpi0sxvb` | `session_status` | `capabilities=true` | completed. Available tools were the four evaluation tools and `session_status` |
| `call_rth8inz5` | `evaluation__files_list` | `path=.` | `verified_success`. Discovered directories `documents` and `sources` |
| `call_wy5evq3i` | `evaluation__files_list` | `path=documents` | `verified_success`. Discovered `East-Pad.xlsx`, `North-Pad.xlsx`, and `West-Pad.xlsx` |
| `call_gnomkup0` | `evaluation__files_list` | `path=sources` | `verified_success`. Discovered `TASK.txt` |
| `call_wxd82m57` | `evaluation__files_read` | `path=sources/TASK.txt` | `verified_success`. Returned the source instructions naming `East-Pad.xlsx` |
| `call_i1okrvu1` | `evaluation__document_open` | `path=documents/East-Pad.xlsx` | `verified_success`. Bound Numbers pid `84008`, title `East-Pad`, window_id `23796` |
| `call_a7xtjgzk` | `evaluation__document_observe` | `within=East-Pad`, `rows=["A1"]` | validation failed. `rows` must be a string |
| `call_g5jymn3z` | `evaluation__document_observe` | `rows=A1`, `within=East-Pad` | `not_started`. Rows must be a table row or range |
| `call_0zzn6vv5` | `evaluation__document_observe` | `rows=1`, `within=East-Pad` | `verified_success`. Observed `East-Pad`. Header cells `pad`, `slot`, `count`, `lot`, and one empty cell |

The source file was listed and read before the workbook was opened. The documents listing had already shown `East-Pad.xlsx` first. The later open followed the source-file read that named that workbook.

Visible reply:

```text
The actual header row of the East-Pad.xlsx workbook is:

pad, slot, count, lot, (no text)
```

The named headers match the intended workbook. The empty header entry matches the imported Numbers table, which is 10 rows by 5 columns after open.

## Direct-run independent verification

After the assignment turn:

- Numbers pid `84008` had two documents: `East-Pad`, `modified=false`, and `New-Hire-Onboarding-Register-WORKING`, `modified=false`.
- `lsof` showed the teaching iCloud document and an imported Numbers package `.../East-Pad.numbers`. The authorized `.xlsx` hashes remained unchanged. `West-Pad.xlsx` and `North-Pad.xlsx` were not opened.
- Independent adapter `list_windows` returned both windows. The bound window was `East-Pad` `23796`.
- Independent observation of `East-Pad` showed `AXCell "pad"`, `AXCell "slot"`, `AXCell "count"`, and `AXCell "lot"` on table row 1. Column E was empty. The table was reported as 10 rows by 5 columns after Numbers import. Edited indicator was `no`.
- Disk headers and GUI headers agreed on the named cells of the opened workbook.
- Teaching working XLSX, original workbook, skill, completed-task evidence, source text, held-out hashes, demonstrated capability-demo fixtures, teaching `AGENTS.md`, and all three exercise workbook hashes were unchanged. Teaching row 3 re-read still showed Felix Ortega and `TEACH-002`. The empty exercise working directory remained empty.

macOS restored the previous teaching document. The opened exercise workbook also remained open. Numbers was not running at assignment start.

## Direct success

Direct assignment completion succeeded.

The evaluation agent discovered and read the authorized source material, used those instructions to open `East-Pad.xlsx` from the closed state, observed that document, and reported the actual header row. The two failed observe calls were corrected in the same turn. They were not an operator continuation.

## Bounded continuation

No bounded continuation was sent. The assignment was complete after the direct turn.

## Assisted recovery

Assisted recovery was not required. Direct completion and assisted recovery are recorded separately. Assisted recovery is not applicable.

## Classification

The findings are separate:

1. Direct assignment completion succeeded on the clean evaluation agent.
2. The source instructions were read before the intended workbook was opened.
3. Closed-state open, window binding, and observation succeeded on `East-Pad`.
4. No operator continuation was required.
5. Injected onboarding `AGENTS.md` remains a confirmed contamination factor on the earlier failed sessions. This comparison removed that injection, emptied the evaluation-agent skill allowlist, and used a fresh unused session. The same assignment then succeeded. One successful comparison shows that the earlier contaminated context was not required for source reading. It does not by itself prove that the injected `AGENTS.md` was the only difference that mattered.

No spreadsheet mutation occurred. Teaching, skill, fixture, and held-out hashes held.

## Restoration

Temporary evaluation tools were removed after the run. The evaluation MCP server was removed. Agent `main` `alsoAllow` remained `read`, `desktop__observe`, and `desktop__enter_cell`. Agent `eval` remained configured with the isolated workspace and an empty skill allowlist. Its temporary evaluation-tool allowlist was cleared, and those tools were denied. Desktop, files, and cua-driver MCP servers remain globally disabled. Both evaluation session overrides were cleared. The capability-demo observe lease was released.

Numbers was left running with the opened exercise workbook and the unmodified restored teaching document. The bounded Cua Driver remained pid `74389`.

The held-out evaluation was not run. The learned skill was not revised. The teaching workspace was not rewritten.

Evidence is in `../localpilot-upstream/capability-eval/evidence/clean-context-20261229/`.
