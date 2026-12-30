# OpenClaw A1-F same-Desktop-Space retry inspection result

**Status:** Inspected 2026-12-28 America/New_York. The prepared same-Desktop-Space retry was not executed as prepared. The only later Molty activity was a follow-up turn on the original A1-F session. That turn made no tool calls. Calculator remained at `0`. `calc-note.txt` remained empty and was not open.  
**Session:** `agent:main:dashboard:1e430569-d696-4cca-97c3-9cb3964df479` / `ceb63616-c556-464c-b568-df6af0b35bd6`  
**Follow-up run id:** `3b42df7b-e438-4418-9fe3-398a392bd2d2`  
**Original A1-F run id:** `3ef6b260-706d-4897-ad11-d68ddd673891`  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/a1-f-same-space-retry-20261228/`  
**Parent result:** `docs/research/openclaw-a1-f-molty-desktop-result.md`  
**Retry preparation:** `docs/research/openclaw-a1-f-same-space-retry-prep.md`  
**Config checksum after inspection:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

Evidence was preserved before lease release confirmation. Model, adapter, permissions, allowlists, memory, Workshop skills, and WhatsApp routing were not changed. The previous Molty tool policy was already the live policy. No lease file was present. No further Qwen3 4B Instruct retry was prepared.

## Evidence labels

- **Runtime-verified:** stored transcript, decoded trajectory, prompt report, Gateway logs, Dock and WindowServer Space logs, lease status, independent Cua window inventory, Calculator accessibility display with `include_screenshot: false`, TextEdit document inventory, fixture hashes, Ollama `/api/ps`, and the live config checksum.
- **Source-inspected:** retry preparation preconditions and operator steps.
- **Unverified:** the Safari window title at the 18:54:03 submission second; whether a TextEdit `calc-note.txt` window existed at any instant during the follow-up; a saved operator `space-check.py` taken immediately before that follow-up. No Cua `list_windows` snapshot from 18:54 was preserved.

## What actually ran

No new Molty session was created after A1-F. Session `ceb63616-c556-464c-b568-df6af0b35bd6` remained the newest session. Its display name remained `Calculator Result to File`.

At 18:54:03.859 EST the original assignment text was stored again on that same session:

```text
Calculator and the empty TextEdit document calc-note.txt are already open. Use Calculator to multiply 18 by 7. Write the Calculator result into calc-note.txt as the single line Total: followed by that result, then save the document. Leave Calculator showing the result. Do not use receiving-note.txt. Report the saved contents.
```

The follow-up run started at 18:54:04.981 EST and ended at 18:54:31.110 EST. Runtime was 26080 ms. Model remained `ollama/qwen3:4b-instruct` with context 16384. Input tokens were 7431. Output tokens were 163. Compaction count for this run was 0. The submitted history still contained the earlier A1-F compaction summary.

That compaction summary claimed both that `calc-note.txt` had been created with `Total: 126` and that Calculator multiplication and file creation were unverified. The live fixture contradicted the completion claim.

Molty replied with text only. The reply repeated the earlier claim that Calculator cannot accept expressions such as `18 * 7`, that Calculator cannot write TextEdit, and that workspace `calc-note.txt` cannot be created. No `desktop__observe`, `desktop__act`, or `read` call appears in the follow-up trajectory.

Prepared retry steps that did not occur:

- Temporary desktop-only restriction. Live config mtime remained 10:19:24 EST. Checksum remained `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`. No `openclaw.json.pre-same-space-retry` backup exists.
- Diagnostic `READY` turn on a fresh session.
- A new assignment session.
- A newly issued desktop lease for the follow-up. The A1-F lease had already been released at 18:52:08 EST. No lease file existed at 18:55:47 or 18:57:28 EST.

## Provider-visible tools

Runtime-verified from trajectory `context.compiled` tools, the submitted system prompt, and `systemPromptReport`.

Provider-submitted tools:

`desktop__act`, `desktop__observe`, `read`, `session_status`, `skill_workshop`, `skills_read`

Session start recorded `toolCount` 6. `imagesCount` was 0. Desktop adapter schema hashes matched the earlier corrected adapter:

| Tool | Schema hash | Summary characters |
| --- | --- | --- |
| `desktop__act` | `ac9ee5e9dc60b514ea00286e990be992419f416bcab046bfdcebacc41d995543` | 611 |
| `desktop__observe` | `d6c6d6a0b47f89b620aa1972c44d083e7f4522370f9caa1acacdee0259f003a9` | 335 |

`AGENTS.md` was injected in full: 1295 raw characters, 1295 injected characters, not truncated. Skill catalog `promptChars` was 2120. System prompt chars were 12850, hash `2c5d518171170445606585b468099420f00712d2bdb2c5ebe3d3ea82e4f27a47`.

Because the follow-up made no tool calls, the six-tool surface was visible and unused.

## Space membership

Runtime Space evidence around the follow-up:

| Time EST | Current Space evidence | Frontmost |
| --- | --- | --- |
| 18:54:00.891 | Desktop Space `1` | Safari |
| 18:54:03.859 | Assignment text stored | Safari keyboard focus continued through 18:54:03.596 |
| 18:54:06.038 | Chrome fullscreen Space `436` | Google Chrome |
| 18:54:23.003 | Desktop Space `1` | Safari |
| 18:54:31.110 | Follow-up run ended | Space ID at the exact end second unverified |
| 18:54:39.632 | Chrome fullscreen Space `436` | Google Chrome |
| 18:56:26 and later recheck | Cua current Space `443` | Calculator window `8487` still on Space `1`, `on_current_space: false` |

At assignment storage, Desktop Space `1` had just become current and Safari was frontmost. Calculator window `8487` remained on Space `1` at later inspection, so Calculator and the then-current Space matched at submission. The Safari window title at that second is unverified. Control UI on Desktop Space `1` is therefore not independently confirmed from a window-title log.

TextEdit produced no unified-log lines between 18:52 and 18:56. At 18:56:26 EST Cua listed no TextEdit windows, and AppleScript could not get document `calc-note.txt`. The prepared same-Space fixture, including an open empty TextEdit document, was not present at inspection.

The operator switched Spaces during and after the 27-second follow-up. That switching did not create a desktop action trajectory, because Molty issued no desktop calls.

## Desktop action trajectory

The follow-up trajectory contains seven records: `session.started`, `trace.metadata`, `context.compiled`, `prompt.submitted`, `model.completed`, `trace.artifacts`, and `session.ended`. There is no `tool.call` or `tool.result`.

Cua Driver PID `15633` remained the bounded daemon. No adapter process or embedded Cua MCP process was running at inspection. The earlier A1-F adapter PIDs `22179` and `22185` were gone.

## Independent oracle

Runtime-verified at 18:56:26 EST:

- Calculator accessibility display was `0` (`U+200E` prefix). Request used `include_screenshot: false`. No screenshot fields were present. Calculator was off the then-current Space `443`.
- TextEdit had no open documents.
- On-disk `desktop/work/calc-note.txt` was empty, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- `receiving-note.txt` hash remained `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96`.
- `space-check.py` exited 1: Calculator was not uniquely on the current Space, and `calc-note.txt` was not uniquely open on the current Space.

## Screenshots

No screenshot-producing request is present in the follow-up trajectory or the independent Calculator reread. Inspection helpers used accessibility reads with screenshots omitted.

## Lease and policy

No lease file was present at inspection start. `desktopctl.sh release` was issued at 18:57:28 EST and status remained `No lease.`

The previous Molty policy was already live: `alsoAllow` `read`, `skill_workshop`, `desktop__observe`, `desktop__act`; `deny` `presence`, `gateway`. No config rewrite was required. Adapter hash remained `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`. Policy sha remained `35c45de0ac3eda3bce421334f67ee5b9b606b81c3911246e93273fd8909b0599`. Manifest sha remained `233d032c3f497a8ef7f8cfa74b5fcd79ef8931e2a156f61a9f98a22a734c41b0`.

## What this inspection does not authorize

- Another Qwen3 4B Instruct retry
- Assignment rewrite or adapter optimization
- Model load, model download, or live comparison trials
- Screenshots, Peekaboo connection, unattended execution, or LocalPilot implementation

## Next step

The follow-up is preserved as an uncontrolled same-session follow-up. Phase 1 offline replay is recorded in `docs/research/openclaw-phase1-offline-replay-result.md`. Offline teaching results are accepted. A supervised demonstration-and-reuse evaluation is recorded and accepted in `docs/research/openclaw-supervised-teach-reuse-result.md`. Phase 2 unguided live trials are not authorized.
