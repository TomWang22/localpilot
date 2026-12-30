# Approval request: isolated visual perception

**Status:** Approved and executed 2026-12-28 America/New_York. Result: `docs/research/capability-exploration-observation-result.md`.  
**Parent plan:** `docs/research/capability-exploration-plan.md`

## Request

Approve one supervised, isolated visual-perception exploration that keeps the primary model and starts no desktop mutation.

## Scope

Allowed if approved:

- Load already-downloaded `qwen3-vl:2b` only for image description
- Keep `qwen3:4b-instruct` as the primary agent model
- Capture **one approved application window** at a time, Calculator or TextEdit
- Use Cua `get_window_state` with `include_screenshot: true`, or adapter observe with `geometry=true`, on that one window
- Save the image locally for the operator and the vision check
- Run `openclaw infer image describe` or an equivalent local describe call
- Unload `qwen3-vl:2b` afterward

Not included:

- Full-display capture or `get_desktop_state`
- `screenshot_out_file` unless the approved capture path names it
- `cua-perception` install or model download
- Peekaboo attach or launch
- OpenClaw.app launch
- Native `computer` tool exposure
- Click, type, save, or other mutation grounded on vision
- Primary-model replacement
- Setting `imageModel` as a persistent config change unless this approval is later extended
- Additional applications

## Why this is separate

Screenshot capture needs Screen Recording already granted to CuaDriver. This project still requires separate approval before any screenshot. 0B.6 already showed `qwen3-vl:2b` can describe some images and cannot reliably ground coordinates. This request tests isolated perception only.

## Success criteria

- Capture is window-only
- The primary model is unchanged
- The vision model is unloaded afterward
- Results distinguish description success from targeting success
- No desktop mutation occurs

## Stop conditions

Stop if a permission prompt appears, capture would include other windows or the full display, or the operator requests a stop.
