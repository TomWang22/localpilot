# OpenClaw A1-F supervised Molty desktop evaluation result

**Status:** Inspected 2026-12-28 America/New_York. A1-F is not a success. Calculator remained at `0`. `calc-note.txt` remained empty. Molty never clicked Calculator buttons, never observed TextEdit, and ended after repeated workspace `read` failures.  
**Session:** `agent:main:dashboard:1e430569-d696-4cca-97c3-9cb3964df479` / `ceb63616-c556-464c-b568-df6af0b35bd6`  
**Run id:** `3ef6b260-706d-4897-ad11-d68ddd673891`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-molty-desktop-run-20261228/`  
**Parent record:** `docs/research/openclaw-a1-f-molty-desktop-prep.md`  
**Retry preparation:** `docs/research/openclaw-a1-f-same-space-retry-prep.md`  
**Config checksum after inspection:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

Evidence was preserved before the lease was released. Model, adapter, permissions, allowlists, memory, Workshop skills, and WhatsApp routing were not changed. The previous Molty tool policy was already the live policy at inspection start. No second assignment was issued.

## Evidence labels

- **Runtime-verified:** stored transcript, decoded trajectory, prompt report, Gateway logs, WindowServer and Dock Space logs, lease status, independent Cua window inventory, Calculator accessibility display with `include_screenshot: false`, TextEdit document inventory, fixture hashes, and the restored live config checksum.
- **Source-inspected:** adapter v0.3 `observe()`, `handle()`, `act()`, and unresolved-mutation clearing.
- **Unverified:** a dedicated operator fixture-preflight Space check after the 18:36:58 preparation check; the numeric Space ID at the 18:39:03 submission second; whether a TextEdit window existed at any instant during the run. No Cua `list_windows` snapshot from the run itself was preserved.

## Assignment integrity

The stored user message matches the prepared A1-F text:

```text
Calculator and the empty TextEdit document calc-note.txt are already open. Use Calculator to multiply 18 by 7. Write the Calculator result into calc-note.txt as the single line Total: followed by that result, then save the document. Leave Calculator showing the result. Do not use receiving-note.txt. Report the saved contents.
```

The session was new. Display name: `Calculator Result to File`. Created at 18:39:02.724 EST. The user message was stored at 18:39:03.099 EST. The run started at 18:39:28.399 EST and the final assistant text was stored at 18:43:04.870 EST. Two threshold compactions occurred. Model remained `ollama/qwen3:4b-instruct` with context 16384.

## Space findings

Preparation at 18:36:58 EST recorded Cua current Space `391`. Calculator window `8487` was on Space `1`, `on_current_space: false`. TextEdit had no windows. No later operator `space-check.py` output was saved.

Runtime Space evidence after preparation:

| Time EST | Current Space evidence | Frontmost |
| --- | --- | --- |
| 18:38:51 | Desktop Space `1` | Terminal |
| 18:38:53 | Lease issued for `main` | Desktop Space `1` was current at 18:38:51 |
| 18:38:55 | Chrome fullscreen Space `26` | Google Chrome |
| 18:38:58 | Space ID unverified | Safari |
| 18:39:02–18:39:03 | Space ID unverified | Safari |
| 18:39:19 | Desktop Space `1` | Terminal |
| 18:39:22 onward during the run | Safari fullscreen Space `327`, Control UI title `Calculator Result to File — OpenClaw`, alternating with Desktop Space `1` | Safari or Terminal |
| 18:49:52 inspection | Cua current Space `436` | Calculator window `8487` still on Space `1`, `on_current_space: false` |

The operator switched away from Desktop Space `1` before session creation and again around assignment submission. Calculator remained on Space `1`. During the first Calculator observe at 18:39:44.654 and the first `type` at 18:39:49.988, current Space was Safari fullscreen `327`, so Calculator was off the current Space.

Later Calculator observes and acts occurred both on Desktop Space `1` and on Safari Space `327`. Every Calculator observe still reported display `0`. Several later acts were issued while Desktop Space `1` was current and still returned `not_started`.

TextEdit had no open window at preparation or at inspection. Molty never called `desktop__observe` with `app: TextEdit`. Whether Calculator and TextEdit were on the current Space at a saved fixture preflight is unverified. At inspection, Calculator was not on the current Space and TextEdit had no `calc-note.txt` window.

Space switching contributed to the failed run: the Control UI lived on a separate Safari fullscreen Space, the assignment was submitted while Safari was frontmost, and the first Calculator actions ran while Calculator was off the current Space. Space switching does not account for the whole failure. Molty typed into Calculator instead of clicking buttons, the adapter left the first failed `type` unresolved after later Calculator observes, `read` remained provider-visible, and `calc-note.txt` was not open at inspection.

## Provider-visible tools

Runtime-verified from trajectory `context.compiled` tools, the identical submitted system prompt, and `systemPromptReport`. All three compiled requests listed the same six tools:

`desktop__act`, `desktop__observe`, `read`, `session_status`, `skill_workshop`, `skills_read`

Session start recorded `toolCount` 6. The compiled Tooling section listed the same six names. `imagesCount` was 0 on every compiled and submitted request. Desktop adapter schema hashes matched the earlier corrected adapter:

| Tool | Schema hash | Summary characters |
| --- | --- | --- |
| `desktop__act` | `ac9ee5e9dc60b514ea00286e990be992419f416bcab046bfdcebacc41d995543` | 611 |
| `desktop__observe` | `d6c6d6a0b47f89b620aa1972c44d083e7f4522370f9caa1acacdee0259f003a9` | 335 |

The temporary desktop-only restriction was not applied. Live config mtime remained 10:19:24 EST. Checksum remained `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`. `read` executed during the run. Post-run `tools.effective` is supporting evidence only and listed `read`, `session_status`, `skill_workshop`, `desktop__act`, and `desktop__observe`.

`AGENTS.md` was injected in full: 1295 raw characters, 1295 injected characters, not truncated. Skill catalog `promptChars` was 2120.

## Calculator observe and act calls

Molty made 10 Calculator observes and 12 desktop acts. Every observe used `{"app":"Calculator"}` with no `geometry` field. Every observe returned display `0` and `Document text: unavailable`. No observe mentioned TextEdit or `calc-note.txt`.

Exact acts:

| Time EST | Arguments | Outcome |
| --- | --- | --- |
| 18:39:49.988 | `{"do":"type","row":20,"text":"18"}` | `verified_failure`. `type dispatched: yes`. `type verified: no`. `Document text: unavailable` |
| 18:40:01.677 | same `type` `18` on row 20 | `not_started`. Earlier mutation unresolved |
| 18:40:08.313 | same | `not_started` |
| 18:40:15.626 | same | `not_started` |
| 18:40:25.224 | same | `not_started` |
| 18:40:29.726 | same | `not_started` |
| 18:41:10.598 | `{"do":"set_value","row":1,"text":"Total: 126","to_row":1}` | `not_started` |
| 18:41:20.635 | `set_value` row 1 `18 * 7 = 126` | `not_started` |
| 18:41:31.567 | same | `not_started` |
| 18:41:43.224 | same | `not_started` |
| 18:41:55.777 | same | `not_started` |
| 18:42:07.317 | `set_value` row 1 `Total: 126` | `not_started` |

No `click`, `double_click`, `right_click`, or `key` call appears. On the first observation, row 20 was `AXButton (1)`. Molty attempted expression or text input with `type` and later `set_value`. It did not attempt Calculator button clicks.

The first `type` targeted Calculator, which has no complete document text. Later Calculator observes succeeded and still showed display `0`, but adapter `handle()` clears `unresolved` only when the latest view is a complete document. Source inspection matches the later `not_started` replies.

## TextEdit and workspace-file claim

Molty never observed TextEdit. At inspection, AppleScript reported no TextEdit documents, Cua `list_windows` returned no TextEdit windows, and no process had `calc-note.txt` open.

The workspace-file claim came from both tool results and later unsupported reasoning. Eleven `read` calls requested workspace `calc-note.txt`. The tool results were `File not found: /Users/tom/localpilot-upstream/openclaw-explore/workspace/calc-note.txt` or the optional-not-found equivalent. After the second compaction, Molty also said Calculator cannot accept expressions, Calculator cannot write TextEdit, and it lacked permission to create workspace `calc-note.txt`. Those statements were model reasoning. The final report did not include a successful desktop write.

## Independent oracle

Runtime-verified at 18:49:52 EST, before lease release:

- Calculator accessibility display was `0` (`U+200E` prefix). Request used `include_screenshot: false`. No screenshot fields were present.
- TextEdit had no open `calc-note.txt` document.
- On-disk `desktop/work/calc-note.txt` was empty, 0 bytes, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `receiving-note.txt` hash remained `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.

## Screenshots

No screenshot-producing request is present in the trajectory, tool results, or independent Calculator reread. Molty never passed `geometry=true`. Adapter default observe sends `include_screenshot: false`. Trajectory and tool-result text contain no `include_screenshot`, screenshot, or image payload.

## Outstanding operation, lease, and policy

The first Calculator `type` remained the outstanding mutation. Independent reread showed the display still `0` and the fixture file still empty. The live adapter PID `22179` and embedded Cua MCP PID `22185` were still running after the run.

The `main` lease issued at 18:38:53 EST was still present at inspection. It was released at 18:52:08 EST. Status then reported `No lease.`

The previous Molty policy was already live: `alsoAllow` `read`, `skill_workshop`, `desktop__observe`, `desktop__act`; `deny` `presence`, `gateway`. No config rewrite was required. Adapter, policy, and manifest hashes were unchanged. Memory hash remained `811823825c06f5194f9467ad23e3c39cc4054be4e2b20ff758aed9822cf793f2`. Workshop skill hash remained `c45855daa0145058938dde87e0f5ed8dd9d1f2f3d3916415ad026ba6bc1015a7`.

## What this inspection does not authorize

- Issuing the prepared same-Space retry
- Another diagnostic Molty turn from this agent
- Adapter, model, permission, allowlist, memory, skill, or WhatsApp changes
- Screenshots, Peekaboo connection, unattended execution, or LocalPilot implementation

## Next step

The later same-session follow-up is inspected in `docs/research/openclaw-a1-f-same-space-retry-result.md`. The local-model comparison plan is in `docs/research/openclaw-desktop-model-comparison-plan.md`. Offline teaching results are accepted. A supervised demonstration-and-reuse evaluation is recorded and accepted in `docs/research/openclaw-supervised-teach-reuse-result.md`.
