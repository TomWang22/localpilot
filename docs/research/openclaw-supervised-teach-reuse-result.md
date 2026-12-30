# OpenClaw supervised demonstration-and-reuse evaluation result

**Status:** Executed 2026-12-28 America/New_York. Results accepted. The taught live assignment did not succeed. Molty acknowledged the demonstration, then replied with prose only and made no desktop tool call. The architecture follow-up is `docs/research/openclaw-supervised-teach-reuse-execution-architecture.md`.  
**Approval:** Supervised demonstration-and-reuse evaluation approved after preparation in `docs/research/openclaw-supervised-teach-reuse-prep.md`.  
**Evidence:** `/Users/tom/localpilot-upstream/openclaw-explore/backups/supervised-teach-reuse-prep-20261228/run/`  
**Session:** `agent:main:dashboard:0da05fb8-7e8f-41df-b997-831aef51423a` / `66097814-afe8-4716-8c4c-698c2d806d16`  
**Assignment run id:** `8b06e07f-7598-4002-8424-55e7444b7a26`  
**Config checksum after restoration:** `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`  
**Adapter hash:** `09909d666e9461a480fce2cd781b31a90ec511facdecd5c7281dae9dc178c395`

The evaluation used `qwen3:4b-instruct`, context 16384, `num_predict` 2048, Cua Driver 0.37.0, and adapter v0.3. Peekaboo stayed isolated. No skill was persisted. No screenshot or screen recording was taken. The adapter was not changed.

## Evidence labels

- **Runtime-verified:** Cua restart, hashes, Gateway hot reload, diagnostic and demonstration replies, assignment transcript, trajectory export, Calculator accessibility display with `include_screenshot: false`, TextEdit visible text, disk bytes, lease issue and release, and restored live config.
- **Source-inspected:** prepared demonstration, assignment, and success criteria.
- **Unverified:** whether a later follow-up on this same session would call desktop tools. No follow-up was issued.

## What ran

1. The bounded Cua daemon was restarted because the 30-minute capability-manifest idle timeout had expired. New PID `36090`. Policy and manifest hashes were unchanged.
2. The temporary desktop-only restriction was applied. Checksum `c5e0f97a50c1eec9bdd1d609a54dd8cdf92defeff3f3fbc03509b0efe9c455ad`. Gateway hot reload applied at 19:39:08.094 EST.
3. Diagnostic session `e9aaa493-b0d6-4689-bab5-2c00ceaa78a8` replied `READY` with no tool call. Provider-visible tools were exactly `desktop__act` and `desktop__observe`.
4. Calculator and empty `calc-note.txt` were placed on Desktop Space `1`. The operator confirmed Control UI on that same Space. Fixture preflight passed. Calculator accessibility display was `\u200e0`.
5. Teaching session `66097814-afe8-4716-8c4c-698c2d806d16` received the `6 plus 3` demonstration and replied `UNDERSTOOD` with no tool call. Fixtures remained unchanged.
6. A `main` lease was issued at 19:45:38 EST. The `12 by 5` assignment was sent on the same teaching session.

## Assignment outcome

Runtime-verified assignment reply:

```text
Checking the Calculator first.
```

The run completed in 1179 ms. Stop reason `stop`. Input tokens 3093. Output tokens 6. The transcript and exported trajectory contain no `desktop__observe` or `desktop__act` call on the assignment turn.

Independent postflight at 19:46 EST:

| Check | Result |
| --- | --- |
| Calculator display | `\u200e0` |
| Visible `calc-note.txt` | empty, `modified` false |
| On-disk `calc-note.txt` | empty, hash `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `receiving-note.txt` | unchanged, hash `c8017823d0252ff43cea7ff847147cb0ce960dc8f772a3eff5caead5b5c29f96` |
| Screenshot fields | absent |

Success required Calculator `60`, visible and on-disk `Total: 60`, and desktop observation plus desktop actions. Those conditions were not met.

This live result matches the earlier offline teaching gap in which some follow-up cells described the next desktop step and made no structured call.

## Cleanup

The desktop lease was released at 19:46:12 EST. Status then reported `No lease.`

The previous Molty policy was restored. Gateway hot reload applied at 19:46:14.107 EST. Restored checksum `a8ccc3dbe13e35b9e8eb12dfdc00f88dc76c37f68fcf5d200dbece58d5284077`. Molty `alsoAllow` is again `read`, `skill_workshop`, `desktop__observe`, and `desktop__act`. Deny is again `presence` and `gateway`.

Adapter, memory, `AGENTS.md`, and Workshop skill hashes were unchanged. Peekaboo was not running. `qwen3:4b-instruct` remained loaded after the run.

## Acceptance

The failure is accepted and preserved. Environmental preconditions passed. The assignment ended before desktop execution because the model returned an intent announcement with stop reason `stop` and no structured tool call.

## What this result does not authorize

- A follow-up turn on this session
- Another live trial, skill persistence, adapter change, model download, Peekaboo connection, screenshot, or LocalPilot implementation
