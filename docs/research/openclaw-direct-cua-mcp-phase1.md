# OpenClaw direct CUA MCP Phase 1

**Status:** Phase 1 prepared 2026-12-27 America/New_York. Direct CUA MCP is registered with read-only tools. No macOS permission was granted. No model was downloaded or loaded. Molty was not assigned an observation task.  
**Target:** OpenClaw `2026.12.21`. Explore Gateway `127.0.0.1:18792`.  
**Backup:** `/Users/tom/localpilot-upstream/openclaw-explore/config/backups/openclaw.json.pre-cua-mcp-phase1-20261227`  
**Backup checksum:** `d9ef67e9460a6544e895999da77d4193389a550678c0f2e073be5eeb52d1e896`  
**Current explore checksum:** `bb0ba4f48eedb471ecafd1f67d15aea01b17b4f617220e1d0245003d88444981`

## What changed

- Registered MCP server `cua-driver` using `/Applications/OpenClaw.app/Contents/Resources/cua-driver` with args `mcp --direct`.
- Tool filter includes only `list_apps`, `list_windows`, and `get_window_state`.
- Driver telemetry and update checks are disabled in the server env.
- Molty (`main`) received those three tools through per-agent `alsoAllow`. Existing Molty tools were copied into that list because per-agent `alsoAllow` replaces the global list.
- Clawrence (`research`) received `tools.deny: ["cua-driver__*"]`.
- Global deny still includes `computer`, `browser`, and `exec`. Filesystem MCP `files` is unchanged.

## Permission identity

Runtime-verified:

- Default `cua-driver mcp` failed because `/Applications/CuaDriver.app` is absent.
- `cua-driver mcp --direct` stayed running as the bundled binary.
- Live codesign identity: Identifier `cua-driver`, Team `FWJYW4S8P8`, Developer ID Application: OpenClaw Foundation.
- `cua-driver permissions status` still looks for daemon identity `com.trycua.driver` and reported unknown.
- Explore Gateway PID `26105` is `node` v26.15.1, Identifier `node`, Team `HX7739G8FX`, parent launchd.
- Direct MCP initialize succeeded. Raw driver `tools/list` still advertised 62 tools. OpenClaw `toolFilter` is the exposure limit.
- `tools.effective` for `agent:main:main` listed configured MCP servers `cua-driver` and `files`, with notice `mcp-not-yet-connected`.
- `tools.effective` for `agent:research:main` listed only `files`.
- Native `computer`, `browser`, and `exec` remained excluded.
- Node Accessibility, Screen Recording, and Event Posting remained false.

The first Accessibility prompt or System Settings row for this path should be checked against the `cua-driver` binary. Whether macOS also attributes the request to `node` remains unverified until the first live Accessibility call.

## Not done

- Accessibility grant
- Screen Recording grant
- Molty observation assignment
- Click, keyboard, `set_value`, or `run_steps`
- WhatsApp desktop operation
