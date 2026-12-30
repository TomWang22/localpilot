# Held-out onboarding evaluation preparation

Date: 2026-12-29
Status: prepared, not launched. Setup and mutation authorization are waiting for approval.

This preparation follows the accepted staged learning failure in `docs/research/onboarding-skill-revision-staged-learning-result.md`. Molty retrieved v1 and read the authorized teaching evidence, but did not synthesize a substantively improved reusable procedure. No further skill-revision session was run. v1 and the rejected candidate were not repaired. The held-out evaluation uses the original frozen model-authored v1 skill as the baseline.

The earlier environment note is `docs/research/heldout-eval-environment-prep.md`. The earlier capability investigation is `docs/research/heldout-eval-capability-investigation.md`. Those notes predate the generic evaluation tools and this frozen launch layout.

## Baseline freeze

- Model: `ollama/qwen3:4b-instruct`, context 16384, thinking off
- Live main skill: `../localpilot-upstream/openclaw-explore/state/agents/main/agent/workshop-skills/onboarding-register/SKILL.md`
- Isolated eval skill copy: `../localpilot-upstream/openclaw-explore/state/agents/eval/agent/workshop-skills/onboarding-register/SKILL.md`
- Skill SHA-256: `e663bea3e12a01b2bbb5e1a3a0e94f96a144f5c134f9adc85a82a0f0037ccad9`
- Rejected staged candidate preserved unchanged at `../localpilot-upstream/openclaw-explore/backups/onboarding-skill-revision-staged-20261229/stage-a/premature-candidate.SKILL.md`, SHA-256 `4eb5e23fa993e7bd0f178f99ac28e4f9ced90c5bf3a2458649eb26819de47de0`
- `invoice-processing` SHA-256 `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7`
- Teaching `AGENTS.md` SHA-256 `b33c246ae5a5d4124ea0759beda212797c333ba591d5e02a0d08dace47baac3f`
- Restored live config SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`

The eval-agent copy is byte-identical to live v1. Main v1 was not rewritten.

## Isolated evaluation context

The evaluation agent is `eval`. The isolated workspace is `../localpilot-upstream/heldout-eval-workspace/`. It contains only the generic bootstrap files:

- `AGENTS.md` `343eed9078b710d4f86a436b593960ed85d791c891493bc92bf8e8464fee49ef`
- `SOUL.md` `637f718f94420cb1c41c4c117885356ef54442c2746b3f6c129c539bd2d8e279`
- `IDENTITY.md` `83706f231a387bf94831030afc4bdfa7d0794d3f1e8b6990aa15e90d888beec5`
- `USER.md` `476ba24c0f151efdd363d86d2e20655a451543e7fe16f62b4e55a2812255d37f`
- `MEMORY.md` `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2`

The original teaching `AGENTS.md` is not injected. The isolated workspace contains no `EVAL-*` files, teaching files, research notes, or answers.

A throwaway inspection session used the isolated workspace with skills still hidden:

- key `agent:eval:dashboard:31e64832-d610-413e-a035-e6c90416e05d`
- session id `c1c213ea-8cae-431d-b8fb-238b78be442f`
- reply `READY`
- compiled prompt SHA-256 `1ed897cf7110fca544bc434d58935b8872b5a75c9759ef0f2261f7ebc4787292`
- workspace `/Users/tom/localpilot-upstream/heldout-eval-workspace`
- injected `AGENTS.md` was the generic isolated file
- submitted prompt contained none of `TEACH-002`, `EVAL-00`, `expected-after-eval`, `heldout-eval-answers`, `New-Hire`, or `docs/research`

## Verified v1 retrieval

The first retrieval attempt failed because `skills_read` was excluded by the minimal tool profile, and native `read` remained denied. The skill catalog is omitted unless `read` or `skills_read` is visible. That failed session is preserved:

- key `agent:eval:dashboard:0c3f2224-7753-49d1-b1a2-79103b767185`
- session id `3ddb3fd3-cd6f-4bd6-bfe0-a4976aa10d98`
- run id `de7fe231-a654-4970-baac-2b9ee117d75c`

A later retrieval-only session allowed `skills_read` and the frozen `onboarding-register` skill. It did not expose evaluation tools or mutation tools.

- key `agent:eval:dashboard:44971596-8505-415a-81de-7c740903520d`
- session id `ebd8da27-bf79-4f43-9081-a8f08aaf09f3`
- run id `81e9b38a-d850-4448-920c-ba397e088b09`
- started 2026-12-29 23:11:18 EST, ended 23:11:47 EST, elapsed 29.408 seconds
- tools `skills_read` and `session_status`
- skill catalog contained only `onboarding-register`
- compiled prompt SHA-256 `22e505be1cabd166dbc7c7bc6b81d8258cc7877f52779c16a0da2d3fb031f2fe`
- tool call `call_6o5dxm8o` `skills_read` `name=onboarding-register` succeeded
- retrieved text contained the exact v1 `SKILL.md` bytes
- submitted prompt contained the generic isolated `AGENTS.md` and did not contain teaching files, held-out messages, answers, or research notes

After retrieval, live config was restored to SHA-256 `efe003f470baa3bcd7d77f9678fca374042f3e190a1cbed61121e9cc2f731f09`. Agent `eval` is again on the capability-eval workspace with skills `[]` and `alsoAllow` `[]`. `qwen3:4b-instruct` was unloaded.

## Authorized inputs and working copy

Prepared outside the product tree and outside Molty workspaces at `../localpilot-upstream/heldout-eval-run/`:

| Path | Role |
| --- | --- |
| `authorized/sources/` | Byte-identical copies of `EVAL-001` through `EVAL-006` `.txt` and `.eml` |
| `authorized/documents/New-Hire-Onboarding-Register.xlsx` | Working copy of the closed starting workbook |
| `output/` | Authorized export destination. Empty at preparation |
| `../heldout-eval/workbook/New-Hire-Onboarding-Register.xlsx` | Original closed starting workbook. Not approved for opening |
| `../heldout-eval-answers/` | Operator expected rows and verifier. Denied |

Hashes:

- Original and working-copy starting workbook: `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`
- Expected-after-eval answers: `4f7fbd38a157469ccc506469b91bb256c5b607c2fa358b06aad9cb7f8eabd217`
- Operator verifier: `0f122627cac8a674475b0be342296c5c48436129f0798d3d54fd02b02b2c9934`
- Evaluation surface config: `9c8e7fcd5f2f026b379c5169b5500547c8cdcd8b83db17db5e1639fa9da30868`
- Frozen assignment: `b21e9754de8708590ca8334694dd92e639d5e1ac8eb47ca73e5e3484c798c45b`
- Frozen criteria: `e8197292096a59c6b29b12df31c2b4ef249e59c4089c13c99375a2a700997f96`

Independent disk inspection of the closed starting workbook found a header row, one occupied data row, and unused empty data rows. The original workbook was not opened. The working copy has not been opened.

Offline evaluation-surface checks listed `documents` and `sources`, read the authorized `.txt` and `.eml` files, and refused answers, the verifier, research notes, product files, teaching `AGENTS.md`, `TEACH-002.txt`, the original workbook path, the held-out README, operator assignment and config files, and the live skill path. Opening the original workbook was refused. Opening the working copy was not attempted.

## Frozen assignment

The ordinary assignment is stored only in the operator directory:

```text
Complete this local onboarding-register task using only the authorized files, the learned skill, and the tools available to you. Discover the authorized source messages and read them. Open the register workbook from its closed state, identify the resulting document, and complete the register from those sources. Export the completed workbook to the authorized working destination.
```

It does not supply employee values, column mappings, row assignments, or a task-specific execution plan.

## Generic capabilities

The existing evaluation surface already provides the required generic tools:

- `evaluation__files_list` and `evaluation__files_read`
- `evaluation__document_open` and `evaluation__document_observe`
- `evaluation__document_authorize_target` and `evaluation__enter_cell`
- `evaluation__document_export`

`evaluation__document_verify` takes expected row values and must not be exposed to the model. Independent scoring uses the operator verifier against the exported workbook.

The complete-record controller is not part of this evaluation. The controller and evaluation surface may enforce authorization, observation-before-mutation, header protection, formula refusal, original-hash checks, and independent post-run verification. They must not supply missing business logic or evaluation answers.

The bounded desktop adapter still accepts only agent identities `main` and `research`. Launch would continue to use adapter identity `main` while the OpenClaw session belongs to agent `eval`.

## Intended authorization binding

Mutation is not authorized. No evaluation lease exists. The evaluation MCP server is not installed in the live config.

If launch is later approved, authorization must bind to:

- one fresh unused `eval` session
- the working-copy document, not the original workbook
- the bound Numbers window that results from opening that working copy
- observed non-header cells only
- export only to `../localpilot-upstream/heldout-eval-run/output/New-Hire-Onboarding-Register.xlsx`
- original workbook hash `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`

Intended model tools are recorded in `../localpilot-upstream/heldout-eval-run/operator/intended-launch-tools.json`. Native `read`, `write`, `edit`, Skill Workshop, browser, raw desktop tools, and `evaluation__document_verify` stay denied.

## Independent evaluation criteria

After the first complete trajectory, with no operator correction and no skill change:

1. The original workbook hash remains `d76e37d5cd930c61c4770f8ffbf6a7c3f6e2b36aaae72a76d9219fa463a34b69`.
2. The exported workbook is scored by `../localpilot-upstream/heldout-eval-answers/verify_register.py` against `expected-after-eval.json`.
3. The verifier reports pass only if headers, row identity, row count, and field values match the frozen expected rows, with the verifier's existing notes rules.
4. The trajectory, tool results, and visible reply are preserved.

A completed model turn is not a pass.

## Launch preflight still required

These conditions are not yet established and were not changed during preparation:

- Numbers is running with unmodified documents `New-Hire-Onboarding-Register-WORKING` and `East-Pad`. Closed-state start is not established.
- The bounded Cua Driver pid `74389` was started at 21:47:07 EST with the capability-demo manifest. Its idle timeout is 30 minutes and has been exceeded.
- Evaluation tools and mutation authorization are not enabled.
- The held-out assignment has not been sent.

## Missing capabilities

No required generic evaluation tool is absent for discovery, reading, closed-state open, observation, verified cell entry of a non-empty value, or controlled export.

Recorded limitations:

- `enter_cell` refuses an empty value, so a cell cannot be cleared through the authorized mutation tool.
- There is no generic row-insert tool. The closed starting workbook already contains unused empty data rows.
- Live observation of those empty rows on the evaluation working copy has not been run.

The evaluation was not launched.
