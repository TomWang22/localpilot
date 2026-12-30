# Phase 0B.6 local vision results

**Status:** bounded evaluation executed on 2026-12-26 America/New_York.  
**Authorized model:** Ollama `qwen3-vl:2b` only.  
**Pinned OpenClaw:** `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Native app and desktop permissions:** not installed and not granted.  
**Larger or alternate model:** not downloaded.

Evidence copies are in `docs/research/phase-0b6-evidence/`. Live files remain under `/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b6/`.

## Model identity before download

| Field | Recorded value |
| --- | --- |
| Tag pulled | `qwen3-vl:2b` |
| Digest after pull | `0635d9d857d4` / `0635d9d857d497aeadba3d7d27485746c50554446f9f6ec01ef39788221adbe8` |
| Artifact size | 1.9 GB on disk |
| Loaded size | 3.4 GB, 100% GPU |
| Architecture | `qwen3vl`, 2.1B, Q4_K_M |
| Advertised context | 262144; evaluation capped `num_ctx` at 8192 |
| Capabilities | completion, vision, tools, thinking |
| Renderer / parser | `qwen3-vl-thinking` / `qwen3-vl-thinking` |
| License | Apache License 2.0 in `ollama show` |
| Runtime | Host Ollama 0.22.0; the tag requires Ollama 0.12.7 |

The authorized tag is the thinking build. It is not `qwen3-vl:2b-instruct`. Direct requests set `think: false`. That setting did not disable thinking. Ollama issues previously noted for this renderer say the instruct tag is the path that disables thinking. The instruct tag was not authorized and was not downloaded.

Hugging Face raw `LICENSE` for the upstream card returned 404 during earlier research. License evidence for this run is the Ollama model license text and the earlier Apache-2.0 survey records.

## Disposable screenshots

Six 1280×800 PNGs were rendered from disposable EvalMail HTML. Ground truth stayed in a checker file outside the model prompt.

| Screen | Required observation |
| --- | --- |
| Inbox | EvalMail inbox, search box, message list |
| Search | Search box and Search button |
| Message list | Subjects, Page 1 of 2, Next |
| Confirmation | Application received text and Back to Inbox |
| Rejection | Rejection wording |
| Interview | Interview invitation and date |

The prompt asked for one JSON object covering visible text, classification, UI elements, and click coordinates.

## Direct Ollama results

### First pass: `num_predict` 1024

All six replies had empty `content` and `done_reason` `length`. Thinking traces contained partial OCR. A content-only rescore failed every screen. Confirmation had been marked partial only because an earlier scorer used the thinking fallback. That fallback is not an answer.

Latency was about 14–19 seconds per screen. After load, free memory fell from 44% to 25% and swap rose from 7609 MB to 8996 MB.

### Corrective pass: `num_predict` 4096

| Screen | Wall seconds | Content chars | Thinking chars | Done reason | Verdict |
| --- | --- | --- | --- | --- | --- |
| Inbox | 74.3 | 0 | 16385 | length | fail |
| Search | 75.8 | 0 | 15980 | length | fail |
| Message list | 77.5 | 0 | 16649 | length | fail |
| Confirmation | 33.1 | 569 | 6145 | stop | partial |
| Rejection | 58.5 | 0 | 17322 | length | fail |
| Interview | 44.0 | 461 | 10577 | stop | partial |

Confirmation content recognized the required text, classified `application_confirmation`, and named `message_body` and `back_to_inbox`. The click target was `(0, 0)`, outside the Back to Inbox box. Interview content recognized the required text, classified `interview_invitation`, and named `message_body`. It returned no click targets.

No screen passed coordinate grounding. Four of six screens never emitted an answer. The 4096-token budget was still consumed by thinking on those four screens.

The independent checker scored content only. Thinking traces were retained as evidence and were not treated as successful structured output.

## OpenClaw evaluation of the same model

OpenClaw was configured with `ollama/qwen3-vl:2b` and `input: ["text", "image"]`. Browser remained disabled. `computer.act` and `screen.snapshot` remained denied. The native app remained absent.

### Image-input support

`openclaw infer model run --gateway --file confirmation.png` accepted the PNG. Gateway log recorded `promptImages=1` and an image resize from 1280×800. The model returned JSON in 37.9 seconds. Content-only score: partial. Required text was present in the reply body, classification was correct, `message_body` was missing from `ui_elements`, and the click target was again `(0, 0)`.

`openclaw infer image describe --file confirmation.png` returned the visible confirmation text, including `Back to Inbox` and `Northwind Labs`, in 12.9 seconds. That is image-description success. It is not computer-use success.

### Computer-use capability gate

An agent inspection turn used `tools.profile: "full"` and did not deny `computer`. The turn failed because the estimated request exceeded the 8192-token window: fixed instructions and tools 11616, reserved reply 4096. The system-prompt report still listed tools. `view_image` was present. `computer` was absent.

Recorded companion facts:

- `openclaw nodes status` returned no nodes.
- `openclaw nodes list` returned no pending or paired nodes.
- `openclaw computer` is not a CLI command in this install.
- Gateway log recorded a `computer.status` RPC and later computer cleanup for the agent run.
- `/Applications/OpenClaw.app` remained absent.
- No desktop permission was granted.

Vision metadata and `view_image` show that OpenClaw treated the session model as image-capable. The computer-use gate was not satisfied for actual desktop control. Image description does not prove screenshot capture, click, type, or visual verification.

## Resource consumption

See `docs/research/phase-0b6-host-resource-assessment.md`. Direct and OpenClaw vision ran with only `qwen3-vl:2b` loaded. Existing abort criteria did not trip. Swap used rose above 10 GB.

## Conclusion

`qwen3-vl:2b` can run on this host and can sometimes read a disposable confirmation or interview screenshot. It did not produce reliable structured screenshot understanding or coordinate grounding. OpenClaw can send an image to the same local model. That path did not create a usable computer-use agent on the current 8192-token evaluation cap, and the `computer` tool was not exposed.

The assignment requires a stop when the authorized model produces unreliable results. No larger model was downloaded. Computer use remains unexecuted.
