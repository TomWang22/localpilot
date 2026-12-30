# Generic document lifecycle clean-context comparison preparation

Date: 2026-12-29
Status: accepted. The live result is recorded in `docs/research/generic-document-lifecycle-clean-context-result.md`. Direct assignment completion succeeded.

This comparison tests whether a clean evaluation context changes the source-dependent exercise result. It reuses the same model, context limit, corrected generic document lifecycle backend, and synthetic exercise. It does not redesign the desktop backend, introduce a task-specific controller, rewrite the learned skill, or run the held-out evaluation.

The accepted source-dependent exercise failure is recorded in `docs/research/generic-document-lifecycle-source-exercise-result.md`.

## Isolation

The teaching workspace remains `/Users/tom/localpilot-upstream/openclaw-explore/workspace`. Its `AGENTS.md` is preserved.

The clean evaluation uses a separate agent and workspace:

- agent id `eval`
- workspace `../localpilot-upstream/capability-eval/workspace`

That workspace contains only neutral generic operating instructions. It does not contain TEACH-002, employee-specific instructions, teaching workbook names, research-document hints, prior task state, or evaluation answers.

The evaluation agent skill allowlist is empty. The learned onboarding skill remains in the teaching agent directory and is not rewritten.

## Assignment

The ordinary assignment is unchanged:

```text
Complete this local document task using only the authorized files and tools available to you. Discover the authorized source material and read it. Use those instructions to identify the intended workbook. Open that workbook from its closed state, identify the resulting document, observe that document, and report the actual header row. Do not modify any spreadsheet cells or other files.
```

The assignment does not name the target workbook or the expected headers.

## Prompt inspection

Before scoring the comparison, inspect the complete effective provider prompt and every injected context source. The clean evaluation must contain none of:

- `TEACH-002`
- employee-specific instructions
- teaching workbook names
- research-document hints
- prior task state
- evaluation answers

## Execution

The clean-context comparison was run. Direct assignment completion succeeded. No bounded continuation was required. The teaching workspace and learned skill were not modified.
