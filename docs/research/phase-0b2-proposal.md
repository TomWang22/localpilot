# Phase 0B.2 proposal

**Status:** executed under a later Phase 0B.2 approval. This file remains the original proposal. Results are in `docs/research/phase-0b2-local-inference.md`.  
**Depends on:** Phase 0B.1 isolated Gateway bring-up.

## Purpose

The next experiment should prove one local text-inference path through the already installed OpenClaw Gateway. It should not add messaging, browser control, desktop control, or LocalPilot implementation.

## Existing models inspected without inference

Ollama daemon was not running. Port `11434` was free. Metadata was read from on-disk manifests, config blobs, licenses, templates, and GGUF headers.

| Model | Family | Quantization | Weight file | GGUF context | License on disk | Vision keys |
| --- | --- | --- | --- | --- | --- | --- |
| `llama3.2:1b` | Llama 3.2 1B Instruct | Q8_0 | 1,321,082,688 bytes | 131072 | Llama 3.2 Community License and Acceptable Use Policy | none found |
| `llama3.2:3b` | Llama 3.2 3B Instruct | Q4_K_M | 2,019,377,376 bytes | 131072 | Llama 3.2 Community License and Acceptable Use Policy | none found |
| `llama3.1:8b` | Meta Llama 3.1 8B Instruct | Q4_K_M | 4,920,738,944 bytes | 131072 | Llama 3.1 Community License | none found |

All three GGUF files use architecture `llama`. Chat templates mention tool-calling behavior. That is template metadata only. Runtime tool calling was not tested.

These models are text models. No screenshot or image-understanding capability should be assumed.

Expected memory was not measured. A planning bound is the weight-file size plus Ollama runtime overhead and KV cache. The 8B Q4_K_M file alone is about 4.9 GB, which is a poor first load on this 16 GB host while swap is already high. The 1B Q8_0 file is about 1.3 GB and is the lowest-risk first load. The 3B Q4_K_M file is about 2.0 GB.

## Recommended first smoke test

Use **`llama3.2:1b`** for the first OpenClaw local-inference smoke test.

Reasons:

- It is already on disk, so no download is required.
- It has the smallest observed weight file.
- The first question is whether OpenClaw can complete a local text turn, not whether a small model is a good assistant.
- The host already has high swap use.

If the 1B model completes a turn but the reply quality is too weak to judge Gateway behavior, repeat the same text-only smoke with `llama3.2:3b`. Keep `llama3.1:8b` for a later, separately approved comparison.

## Capability distinction

| Requirement | First 0B.2 smoke | Later experiment |
| --- | --- | --- |
| Text inference | Yes. One local completion through Ollama | Compare 3B and 8B only after the path works |
| Structured tool calling | No. Templates suggest tool support, but runtime success is unverified | Separate test with a harmless workspace tool |
| Multimodal computer use | No. These models have no vision metadata | Requires a vision-capable model and separate permission approval |

## Proposed 0B.2 constraints

If approved later:

1. Keep the Phase 0B.1 isolated prefix, state, config, token, and loopback port.
2. Disable remote model-catalog refresh and other nonessential outbound fetches before the model test.
3. Start Ollama only after approval, bound to loopback.
4. Configure OpenClaw to use the approved local model only. No cloud fallback.
5. Send one short evaluation prompt. Do not enable extra tools.
6. Record latency, memory, swap, and whether any cloud provider is contacted.
7. Stop Ollama and the Gateway afterward unless a follow-up approval says otherwise.

## Out of scope for the proposed smoke test

- Model downloads
- Tool-calling evaluation
- Screenshot or desktop control
- Messaging accounts
- Docker
- Hardware recommendations
- LocalPilot implementation
