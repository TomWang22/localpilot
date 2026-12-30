# Phase 0B.5 restricted calculator execution proposal

**Status:** proposal only. This document does not authorize execution.  
**Reason:** RW-01A requires exact rates. A0 and A1 arithmetic failed. No first-party restricted calculator was found. Unrestricted shell execution remains prohibited.

## Finding

Pinned OpenClaw `v2026.12.21` exposes several calculation-adjacent paths. None of them is a local deterministic calculator already available to the isolated evaluation session.

| Path | What it is | Why it is insufficient now |
| --- | --- | --- |
| First-party calculator tool | Not found in inspected docs or installed package search | No current tool to enable |
| `exec` | Local command execution | Unrestricted or general shell access is outside the Track A boundary |
| `code_execution` | Documented remote xAI Python | Cloud service; evaluation kept the xAI plugin disabled |
| `llm-task` | Optional JSON-only LLM call | Another model call, not deterministic arithmetic |
| Code Mode | Model-written JavaScript over a hidden tool catalog; Node `vm` or QuickJS | General guest JavaScript, not a restricted arithmetic contract. A1 and A2 runtime reports recorded `codeModeEngaged: false` |
| Tool plugin SDK | `defineToolPlugin` / `api.registerTool`; installed export `openclaw/plugin-sdk/tool-plugin` | Supported extension path, not yet implemented or runtime-tested |

Installed core catalog `src/agents/core-tool-facts.ts` lists `exec`, `process`, and `code_execution`. It does not list a calculator or math tool. Classification: 2.

Classification: documentation and source inspection only. No calculator plugin was installed. No calculator call was executed.

## Proposed later experiment

If a later approval authorizes additional tooling, evaluate a local plugin tool with a narrow contract:

- Tool name reserved for evaluation, for example `eval_rate_calc`
- Inputs: integer counts and a denominator
- Outputs: exact ratios and a recomputation of the three RW-01A rates
- No filesystem access
- No network access
- No shell
- Deny by default except when the evaluation config allowlists that one tool
- Independent checker still recomputes the same arithmetic from the report

The plugin should live outside the product tree until a later implementation phase. This proposal does not add LocalPilot product code.

## Success observation

A later run would pass the calculator condition only if:

- the model emits a structured call with the counts it extracted
- the plugin returns exact rates
- the final report uses those returned rates
- the independent checker recomputes the same values

A correct final number without a recorded tool result would still count as unsupported if the report claims a calculator was used.

## What this proposal does not authorize

- Plugin installation
- `exec` enablement
- Cloud `code_execution`
- Additional RW-01A reruns
- LocalPilot implementation
