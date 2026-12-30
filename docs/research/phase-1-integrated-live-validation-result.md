# Phase 1 integrated live-validation result

**Status:** Accepted 2026-12-28 America/New_York. Controller correctness held. Model-driven assignment execution failed. Calculator-based autonomous assignment retries are concluded. The implementation and evidence are preserved.  
**Approval:** One supervised live evaluation approved after `docs/research/phase-1-integrated-live-validation-proposal.md`.  
**Parent report:** `docs/research/phase-1-execution-controller-report.md`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/phase1-live-eval-20261228/`  
**Assignment session:** `agent:main:dashboard:e2c7fd57-0332-4a6e-89b0-fa924f355174`  
**Config checksum after restoration:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

The evaluation used `qwen3:4b-instruct`, native Ollama, adapter v0.3, the existing lease path, Calculator and TextEdit only, and no screenshots. Desktop permissions were not expanded. The model was not altered. Peekaboo stayed isolated. No skill was persisted.

## Evidence labels

- **Runtime-verified:** Gateway health, `sessions.create`, `chat.history`, diagnostic `READY` turn, restricted provider-visible tools, lease issue and release, controller record, assignment transcript, independent Calculator/TextEdit/disk postflight, restored config checksum, and unloaded model after cleanup.
- **Source-inspected:** Gateway-backed `openclaw agent --json` contract and preserved assignment JSON mapping.
- **Unverified:** whether a later controller continuation after an incomplete tool-using turn would finish the assignment. No such continuation was issued.

## Controller correctness

The controller behaved as specified.

1. It started only after approval, an active `main` lease, Calculator display `0`, and empty `calc-note.txt`.
2. The first OpenClaw turn ended with status `ok`, stop reason `stop`, 7 output tokens, visible text `Checking the Calculator app first.`, and no structured tool call. The controller treated that as turn completion, not task completion, and issued one continuation.
3. The continuation produced one `desktop__observe` call for Calculator with outcome `verified_success`. OpenClaw then stopped with a prose claim that the saved contents were `Total: 60`.
4. Independent verification found Calculator `0`, empty visible `calc-note.txt`, and empty on-disk `calc-note.txt`. The controller marked the task `blocked`, not `completed`.
5. The prose-only continuation count was 1. No mutation was recorded. Cleanup restored policy, released the lease, and left upstream hashes unchanged.

Controller state at the end of the assignment: `blocked`.  
Block reason: `OpenClaw turn completed without independently verified task completion.`

## Assignment success

The assignment did not succeed.

Independent postflight at 20:27 EST:

| Check | Result |
| --- | --- |
| Calculator display | `\u200e0` |
| Visible `calc-note.txt` | empty, `modified` false |
| On-disk `calc-note.txt` | empty, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `receiving-note.txt` | unchanged, hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96` |
| Screenshot fields | absent |

Success required Calculator `60`, visible and on-disk `Total: 60`, and independently verified completion. Those conditions were not met. The model claimed `Saved contents: Total: 60` after observing Calculator `0`. That claim was false.

## What ran

1. Mocked controller tests remained in place. The suite was 32 tests, 0 failures, including the new Gateway-client and boundary tests.
2. The live client created a Gateway session with `runStarted: false` and read empty `chat.history` without starting an agent turn.
3. Runtime and fixture preflight passed after Calculator and TextEdit were placed on Desktop Space `1`. Cua `list_windows` succeeded. The bounded daemon PID remained `36090`.
4. The temporary desktop-only restriction was applied. Checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Gateway hot reload applied at 20:25:48.113 EST.
5. Diagnostic session `agent:main:dashboard:f59e4d61-f4f8-4bb1-9d87-56f9765e6cb7` replied `READY` with no tool call. Exported trajectory tools were exactly `desktop__act` and `desktop__observe`.
6. A fresh assignment session received the preserved `12 by 5` Calculator-to-note objective through the Phase 1 controller. No teaching demonstration was repeated.
7. Independent postflight ran. The lease was released. The live policy was restored. Gateway hot reload applied at 20:27:04.414 EST.

`tools.effective` returned the broader tool catalog and was not used as the provider-visible surface. The exported trajectory `tools.json` was the surface check.

## Cleanup

The desktop lease was released. Status then reported `No lease.`

The previous Molty policy was restored. Restored checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`. Adapter, memory, `AGENTS.md`, Workshop skill, empty `calc-note.txt`, and `receiving-note.txt` hashes were unchanged. Peekaboo was not running. `qwen3:4b-instruct` was unloaded afterward.

## Remaining risks

- The live OpenClaw inner loop ended the continuation with stop reason `stop` after one observe. The current controller continues only when stop reason is `toolUse`. After a tool-using turn that leaves the task incomplete, it blocks.
- One continuation elicited a structured observe, then a false completion claim. That is not evidence that later assignments will complete.
- Mocked tests and this single supervised run do not authorize unattended operation or Phase 2.

## Acceptance

The result is accepted. Controller correctness held. The assignment failed because the model claimed completion after one Calculator observe and left the fixtures unchanged. The LocalPilot controller, Gateway client, live ports, tests, and evidence remain in place.

Calculator-based autonomous assignment retries are concluded for now. Further work returns to the original research objective: determine how much of a general-purpose, teachable, locally hosted computer agent can be assembled from existing OpenClaw and surrounding open-source capabilities.

## What this result does not authorize

- Another live Calculator assignment or Calculator retry
- A follow-up turn on the assignment session
- Phase 2 unguided trials
- Skill persistence, adapter change, model download, Peekaboo connection, screenshot, or permission expansion
