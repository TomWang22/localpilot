# Local multimodal evaluation proposal

**Status:** proposal only. This document does not authorize downloads, model loads, native-app installation, or permission grants.  
**Depends on:** `docs/research/local-multimodal-model-survey.md` and `docs/research/openclaw-native-app-execution-proposal.md`.

## Objective

Determine whether a locally runnable vision model can satisfy OpenClaw's vision gate and interpret disposable screenshots or documents on this host, without treating vendor GUI scores as local evidence.

## Proposed first download set, if later approved

Download one model at a time. Keep `OLLAMA_MAX_LOADED_MODELS=1`. Do not load `llama3.1:8b`.

| Order | Candidate | Why first | Blocker to resolve before product reuse |
| --- | --- | --- | --- |
| 1 | `qwen3-vl:2b` | Smallest Apache-licensed Qwen3-VL Ollama tag surveyed; 1.9 GB | GUI and tool-calling quality unknown |
| 2 | `qwen3-vl:4b` | Next Apache-licensed Qwen3-VL size; vendor visual-agent claims | Projector packaging and memory unknown |
| 3 | `gemma3:4b` | Official Ollama vision tag near current 3B text size | Gemma Terms, not Apache |
| 4 | SmolVLM2 2.2B Q4_K_M | OpenClaw documented local vision recipe | Managed setup documented for Linux x64 only |

Do not start with UI-TARS. Official Ollama library support was not found, and coordinate conventions may not match OpenClaw's screenshot `frameId` contract.

Do not start with Qwen2.5-VL-3B until the research-license versus Ollama Apache discrepancy is resolved.

Qwen3-VL 8B, Qwen2.5-VL 7B, and Gemma 3 12B stay later because of size.

## Bounded runtime checks

Each approved model would get the same disposable fixtures:

1. Load and unload on loopback Ollama or another approved local runtime.
2. Record disk size, load size, and host memory/swap.
3. Describe one disposable screenshot that contains known UI labels.
4. Read one disposable document image with known text.
5. Ask for a structured tool call unrelated to desktop control.
6. Configure OpenClaw `input: ["text", "image"]` and confirm whether the vision gate treats the model as image-capable.
7. Confirm whether `computer` remains omitted while the native app and permissions are still absent.

Stop if abort criteria trip, if a second model loads, or if the model download was not named in the approval.

## Separate vision and reasoning check

A later approved check may set a text primary such as `llama3.2:3b` and an `imageModel` pointing at the approved vision model. That check measures description handoff for inbound media, `view_image`, PDF, or browser screenshots. Computer use still needs the session model to pass the vision gate. A description-handoff pass does not count as computer-use success.

## What this proposal does not authorize

- Any model download
- Any vision-model load
- Native app installation
- Desktop permissions
- Computer-use actions
- LocalPilot implementation

## Sources

- [Local multimodal model survey](local-multimodal-model-survey.md)
- [Ollama vision and image description](https://docs.openclaw.ai/providers/ollama/vision)
- [llama.cpp Provider](https://docs.openclaw.ai/plugins/llama-cpp)
