# Phase 0B.8 browser orchestration analysis

**Status:** source-inspected and compared with the preserved Phase 0B.7 agent trace. The bounded retry was blocked by the resource rule.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Upstream source:** not modified.

## What failed in Phase 0B.7

The task told the model to use only the browser tool against the isolated managed profile and to open the EvalMail inbox. It did not name a profile argument.

Observed:

- One `browser` call failed with `Profile "default" not found. Available profiles: openclaw, user, chrome`
- The model then printed a second tool-call JSON object as text and stopped
- Pre-prompt estimate was `9067` tokens against an `8192` window
- Auto-compaction failed with `unshrinkable_request`
- Exposed tools included `browser`, `presence`, `gateway`, and `session_status`
- Managed tabs did not move

The runtime error is deterministic. The profile name `default` is not a configured profile.

## Schema and defaults

Source inspection:

- `extensions/browser/src/browser-tool.schema.ts` declares `profile` as an optional unrestricted string. The description is `default if omitted.`
- The field is not an enum of configured profile names.
- `extensions/browser/src/browser-tool.ts` sets `effectiveProfile = requestedProfile ?? resolvedBrowser.defaultProfile`.
- `extensions/browser/src/browser/config.ts` uses `browser.defaultProfile` or `DEFAULT_BROWSER_DEFAULT_PROFILE_NAME`, which is `openclaw`.
- `extensions/browser/src/browser/server-context.ts` throws `Profile "<name>" not found` and lists available profiles.

The schema wording invites the model to treat "default" as a value. Omitting `profile` would have selected the configured default. The 0B.7 config set `browser.defaultProfile` to `openclaw`.

## Supported configuration that can remove model profile selection

These controls already exist:

1. Set `browser.defaultProfile` to the intended profile.
2. Instruct the model to omit `profile`.
3. Keep the tool schema unchanged. Upstream source was not edited to pass a test.

Phase 0B.8 used that configuration for the CLI attach: `defaultProfile` was `eval-disposable`, and the built-in `user` profile was never started. That proves the runtime can target a named disposable profile without the model. It does not prove a local model will omit the argument.

A later agent retry should use one available approved model, a short task such as finding and opening one Northwind message, and independent tab verification. It should not rerun the full RW-01 mailbox analytics benchmark.

## Why the retry did not run

The stricter rule forbids loading a model when swap used is already above 6800 MB. During this phase swap used stayed above that threshold. `llama3.2:3b` and `llama3.2:1b` stayed unloaded. The retry is **blocked**, not failed.

## Other orchestration observations

| Topic | Finding | Classification |
| --- | --- | --- |
| Tool-error feedback | The missing-profile error named the available profiles | source-inspected and previously runtime-verified |
| Retry after error | The model described a corrected call, then emitted it as text | previously runtime-verified |
| Context consumption | The 0B.7 prompt exceeded the 8192-token window before the tool result | previously runtime-verified |
| Deterministic profile fallback | Omitted `profile` uses `defaultProfile` | source-inspected |
| Enumerated profile values | Not present in the tool schema | source-inspected |
| Existing-session tabs after stop | `tabs` can observe the live Chrome MCP browser again | runtime-verified |

## Classification

- Profile argument `default` failure: previously runtime-verified
- Schema and default-profile behavior: source-inspected
- Configured disposable default profile: runtime-verified for CLI attach
- Model retry with omitted profile: blocked
