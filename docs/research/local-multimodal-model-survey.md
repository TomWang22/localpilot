# Local multimodal model survey

**Status:** research only. No additional model was downloaded. No vision model was loaded. `llama3.1:8b` stayed unloaded.  
**Research date:** 2026-12-26 America/New_York.  
**Host runtime already present:** Ollama 0.22.0, Apple M2 Pro. Current evaluation models remain text-only Llama 3.2 builds.  
**Rule:** vendor benchmark tables are vendor claims unless LocalPilot reproduced them. None of the models below were runtime-tested in this phase.

OpenClaw vision-gate compatibility is a configuration and catalog question. Source `resolveRunModelHasVision` uses configured model `input` metadata first, then the catalog. `modelSupportsInput` returns false when `input` is missing. The `computer` tool is omitted when `modelHasVision === false`. A model is gate-compatible only after a later config sets `input: ["text", "image"]` or the catalog records image input, and a runtime turn actually exposes vision. That runtime proof does not exist for any model in this survey.

Ollama provider discovery maps a `vision` capability to catalog `input: ["text", "image"]`. Otherwise the discovered model is text-only. Classification: 2. Current evaluation configs set `llama3.2:3b` to `input: ["text"]`.

`agents.defaults.imageModel` can describe images for a text-only primary. Source `view_image` uses that fallback when `modelHasVision` is not true. Media-understanding and PDF tools can also resolve `agents.defaults.imageModel`. Browser screenshot description uses `describeImageFile`. Computer screenshots are returned as image blocks on the `computer` tool result. `computer-tool.ts` has no `imageModel` path. Computer use still depends on the session model's vision gate. Classification: 2.

## Survey method

Inspected official model cards, license files where reachable, Ollama library pages, llama.cpp multimodal docs, and MLX community pages. Hugging Face UI-TARS pages returned HTTP 401 to the research fetch, so UI-TARS weight-card details other than the GitHub license remain incomplete.

Download size is the published artifact size, not measured disk use after a pull. Memory requirements are vendor or packager statements when present. LocalPilot did not measure them.

## Qwen2.5-VL-3B-Instruct

| Field | Record |
| --- | --- |
| Identity | `Qwen/Qwen2.5-VL-3B-Instruct` |
| Revision | Hugging Face card current at fetch; exact commit SHA not recorded |
| License | Hugging Face `LICENSE` is the Qwen RESEARCH LICENSE AGREEMENT, non-commercial. Ollama `qwen2.5vl:3b` page shows Apache-2.0 text. Redistribution terms therefore conflict across publishers |
| Quantization | Ollama Q4_K_M; MLX community 4-bit exists |
| Download size | Ollama `qwen2.5vl:3b` 3.2 GB, 3.75B parameters. MLX `mlx-community/Qwen2.5-VL-3B-Instruct-4bit` page listed 3.07 GB |
| Memory | Vendor card does not state an Apple Silicon RAM figure. LocalPilot estimate: not measured |
| Apple Silicon | Ollama and MLX publish Apple-capable builds. Unverified here |
| Ollama | Listed, requires Ollama 0.7.0. Host Ollama 0.22.0 is newer. Not pulled |
| MLX | Community 4-bit repo exists. Not pulled |
| llama.cpp | Official multimodal docs list `ggml-org/Qwen2.5-VL-3B-Instruct-GGUF` |
| Image input | Vendor and Ollama list text and image |
| Structured tool calling | Vendor claims visual-agent and tool-direction ability. Ollama tool-calling for this tag was not independently verified |
| GUI grounding | Vendor ScreenSpot 55.5 and ScreenSpot Pro 23.9. Vendor claims |
| Documents and screenshots | Vendor DocVQA and structured invoice/form claims |
| Limitations | 3B agent scores are vendor-reported and lower than the 7B ScreenSpot claim. Research license on the upstream 3B weights is a product-redistribution issue |
| OpenClaw vision gate | Would require image-input metadata. Untested |
| Independent evidence | None in this repository |

## Qwen2.5-VL-7B-Instruct

| Field | Record |
| --- | --- |
| Identity | `Qwen/Qwen2.5-VL-7B-Instruct` |
| License | README metadata `license: apache-2.0`. Raw `LICENSE` on `main` returned 404. Ollama `qwen2.5vl:7b` page shows Apache-2.0 |
| Quantization | Ollama Q4_K_M |
| Download size | Ollama 6.0 GB, 8.29B parameters |
| Memory | Not documented by vendor for this host. Not measured |
| Apple Silicon | Ollama listing exists. Unverified here |
| Ollama | Listed, requires 0.7.0. Not pulled |
| MLX | Not re-verified in this phase |
| llama.cpp | Official docs list `ggml-org/Qwen2.5-VL-7B-Instruct-GGUF` |
| Image input | Yes, vendor and Ollama |
| Tool calling | Vendor visual-agent claim. Local tool-calling unverified |
| GUI grounding | Vendor ScreenSpot 84.7, ScreenSpot Pro 29.0 |
| Documents | Vendor DocVQA 95.7, OCRBench 864. Vendor claims |
| Limitations | Larger than the current 3B text model. Host 8B-class loads were previously deferred |
| OpenClaw vision gate | Untested |
| Independent evidence | None here. OpenClaw Ollama vision docs use `qwen2.5vl:7b` as the documented example |

## Qwen3-VL-2B-Instruct / `qwen3-vl:2b`

| Field | Record |
| --- | --- |
| Identity | Upstream `Qwen/Qwen3-VL-2B-Instruct`; Ollama `qwen3-vl:2b` |
| License | Upstream README `apache-2.0`. Ollama page shows Apache-2.0 |
| Quantization | Ollama Q4_K_M |
| Download size | Ollama 1.9 GB, 2.13B parameters |
| Memory | Not measured |
| Apple Silicon | Unverified |
| Ollama | Requires Ollama 0.12.7. Host 0.22.0 is newer. Not pulled |
| MLX | Not verified this phase |
| llama.cpp | Qwen3-VL GGUF support was not confirmed on the fetched llama.cpp multimodal list |
| Image input | Ollama lists vision family capabilities |
| Tool calling | Vendor family claims visual-agent tool use. Local unverified |
| GUI grounding | Vendor family claim of computer and mobile interface operation. Independent GUI score for the 2B tag was not recorded |
| Documents | Vendor OCR and long-document claims |
| Limitations | Smallest Qwen3-VL Ollama tag surveyed. 2K-class context is not the issue here; native 256K is a vendor claim and would still be capped by OpenClaw `num_ctx` |
| OpenClaw vision gate | Untested |
| Independent evidence | None here |

## Qwen3-VL-4B-Instruct / `qwen3-vl:4b`

| Field | Record |
| --- | --- |
| Identity | `Qwen/Qwen3-VL-4B-Instruct`; Ollama `qwen3-vl:4b` |
| License | Upstream README `apache-2.0`. Raw `LICENSE` returned 404. Ollama page shows Apache-2.0 |
| Quantization | Ollama Q4_K_M plus BF16 projector |
| Download size | Ollama model 2.5 GB plus projector 839 MB; page total context is the 4B tag |
| Memory | Not measured |
| Apple Silicon | Unverified |
| Ollama | Requires 0.12.7. Not pulled |
| MLX | Not verified this phase |
| llama.cpp | Not confirmed on the fetched pre-quantized list |
| Image input | Vendor and Ollama |
| Tool calling | Vendor visual-agent claim. Local unverified |
| GUI grounding | Vendor family claim. Independent 4B GUI evidence not recorded |
| Documents | Vendor OCR and document-structure claims |
| Limitations | Projector is a separate artifact. OpenClaw/Ollama packaging of that projector was not runtime-checked |
| OpenClaw vision gate | Untested |
| Independent evidence | None here |

## Qwen3-VL-8B-Instruct / `qwen3-vl:8b`

| Field | Record |
| --- | --- |
| Identity | Ollama `qwen3-vl:8b` |
| License | Ollama page shows Apache-2.0 |
| Quantization | Q4_K_M plus projector |
| Download size | 6.2 GB total; model 5.0 GB plus projector 1.2 GB; 8.19B parameters |
| Memory | Not measured. Larger than the currently approved 3B text load |
| Apple Silicon | Unverified |
| Ollama | Requires 0.12.7. Not pulled |
| Other runtimes | MLX and llama.cpp not verified this phase |
| Image input | Vendor family |
| Tool calling | Vendor family claim |
| GUI grounding | Vendor OSWorld claim is a family claim, not a LocalPilot 8B result |
| Documents | Vendor claims |
| Limitations | Download and likely memory are closer to the deferred 8B class |
| OpenClaw vision gate | Untested |
| Independent evidence | None here |

## UI-TARS-1.5-7B

| Field | Record |
| --- | --- |
| Identity | UI-TARS 1.5 7B. GitHub README currently links `ByteDance-Seed/UI-TARS-1.5-7B` |
| License | GitHub `bytedance/UI-TARS` `LICENSE` is Apache-2.0. Hugging Face card fetch returned 401, so the weight-card license file was not re-read this turn |
| Quantization | Community MLX 4-bit exists |
| Download size | MLX `mlx-community/UI-TARS-1.5-7B-4bit` page listed 4.87 GB. Full-precision size not recorded |
| Memory | Not measured |
| Apple Silicon | MLX community build exists. Unverified |
| Ollama | Official library path `ui-tars` returned 404. Community Ollama tags were not accepted as official image-capable builds |
| MLX | Community 4-bit repo reachable. Not pulled |
| llama.cpp | Not confirmed on the fetched multimodal list |
| Image input | UI-TARS is a GUI vision model by project description. Official Ollama image support was not found |
| Tool calling | Project is a native GUI agent. OpenClaw tool-calling compatibility unverified |
| GUI grounding | Project purpose is GUI interaction. Vendor/project claims only |
| Documents | Not the primary published use |
| Limitations | No official Ollama library image. Coordinate handling is documented by the project as absolute-coordinate based for Qwen2.5-VL-derived models. OpenClaw computer use expects screenshot-relative coordinates plus `frameId` |
| OpenClaw vision gate | Untested. Even a successful load would still need image-input metadata and computer-tool coordinate compatibility |
| Independent evidence | None here |

## Gemma 3 4B / `gemma3:4b`

| Field | Record |
| --- | --- |
| Identity | Gemma 3 4B multimodal; Ollama `gemma3:4b` |
| License | Gemma Terms of Use, last modified 2026-04-01 on the fetched terms page. Not Apache-2.0. Redistribution requires the Gemma notice and prohibited-use terms |
| Quantization | Ollama Q4_K_M plus CLIP projector. QAT tags also listed |
| Download size | Ollama 3.4 GB total; model 2.5 GB plus projector 851 MB; 3.88B plus 420M projector parameters |
| Memory | Not measured |
| Apple Silicon | Unverified here. llama.cpp lists Gemma 3 4B GGUF |
| Ollama | Requires Ollama 0.6. Not pulled |
| MLX | Not verified this phase |
| llama.cpp | Official docs list `ggml-org/gemma-3-4b-it-GGUF` |
| Image input | Ollama marks 4B as vision |
| Tool calling | Not established from the fetched Ollama page |
| GUI grounding | No vendor GUI-agent claim was recorded from the fetched pages |
| Documents | Vendor DocVQA 72.8 for Gemma 3 PT 4B. Vendor claim |
| Limitations | Gemma terms and prohibited-use policy. Text-only 270M and 1B tags are not multimodal |
| OpenClaw vision gate | Untested |
| Independent evidence | A public OpenClaw issue previously cited local Gemma 4 E4B targeting trouble on Windows. LocalPilot did not reproduce it. That issue is not Gemma 3 4B evidence |

## Gemma 3 12B / `gemma3:12b`

| Field | Record |
| --- | --- |
| Identity | Ollama `gemma3:12b` |
| License | Gemma Terms of Use |
| Quantization | Q4_K_M plus projector |
| Download size | 8.2 GB total; model 7.3 GB plus projector 854 MB; 11.8B parameters |
| Memory | Not measured. Larger than current host evaluation loads |
| Apple Silicon | Unverified |
| Ollama | Listed. Not pulled |
| llama.cpp | Official docs list `ggml-org/gemma-3-12b-it-GGUF` |
| Image input | Yes |
| Tool calling | Unverified |
| GUI grounding | No LocalPilot evidence |
| Documents | Vendor DocVQA 82.3 for PT 12B |
| Limitations | Size and Gemma terms |
| OpenClaw vision gate | Untested |

## SmolVLM2-2.2B-Instruct

| Field | Record |
| --- | --- |
| Identity | `HuggingFaceTB/SmolVLM2-2.2B-Instruct` |
| License | Apache-2.0 on the Hugging Face card |
| Quantization | OpenClaw llama.cpp recipe names SmolVLM2 2.2B Q4_K_M |
| Download size | OpenClaw docs: about 1.71 GB including projector. Hugging Face BF16 size not separately recorded |
| Memory | OpenClaw docs: 5 GiB model memory budget for the managed vision recipe |
| Apple Silicon | llama.cpp lists `ggml-org/SmolVLM2-2.2B-Instruct-GGUF`. OpenClaw managed setup is documented for Linux x64 CPU only |
| Ollama | Not verified this phase |
| MLX | Not verified this phase |
| llama.cpp | Listed by ggml-org docs |
| Image input | Vendor card: image, multi-image, video, text |
| Tool calling | Not a published GUI-agent model |
| GUI grounding | Not claimed as a computer-use model |
| Documents | Vendor OCRBench 72.9, DocVQA 79.98. Vendor claims |
| Limitations | OpenClaw managed local OCR/vision setup is Linux x64 only. Docs say small vision models can misread diagrams and spatial relationships. Setup checks basic function, not accuracy |
| OpenClaw vision gate | OpenClaw documents this model as the managed local vision recipe. That recipe was not executed. On this Mac host the automatic setup path is documented as unavailable |
| Independent evidence | None here |

## Moondream 2

| Field | Record |
| --- | --- |
| Identity | `vikhyatk/moondream2`; Ollama `moondream` / `moondream:1.8b` |
| Revision | Hugging Face card recommends revision `2025-06-21` |
| License | Not established from the fetched Ollama or Hugging Face excerpts. Classification incomplete |
| Quantization | Ollama listing 1.7 GB |
| Download size | Ollama 1.7 GB |
| Memory | Not measured |
| Apple Silicon | Hugging Face usage example mentions `mps`. Unverified here |
| Ollama | Listed, 2K context window, text and image |
| MLX | Not verified |
| llama.cpp | Official docs list `ggml-org/moondream2-20250414-GGUF` |
| Image input | Yes |
| Tool calling | Not established |
| GUI grounding | Vendor changelog claims ScreenSpot F1@0.5 80.4 for the 2025-06-21 release. Vendor claim |
| Documents | Vendor OCR and DocVQA changelog claims |
| Limitations | Ollama context window listed as 2K. Vendor limitations include inaccurate statements and weak handling of intricate instructions |
| OpenClaw vision gate | Untested. 2K context is a poor fit for OpenClaw computer-use prompts even if image input works |
| Independent evidence | None here |

## Separate vision and reasoning models

Pinned OpenClaw can split image description from reply generation:

- A text-only primary can keep `input: ["text"]`.
- `agents.defaults.imageModel` or `tools.media.models` can send pixels to a vision model.
- The primary then receives a text description.

Classification: 1.

That split can support inbound media, `view_image`, PDF, and browser screenshot description. It does not by itself open the `computer` tool. Source omits `computer` when `modelHasVision === false`. A later computer-use test therefore needs the session model itself to pass the vision gate, or a later OpenClaw change.

Two loaded models would also violate the reused abort rule of one loaded model unless a later approval changes that rule. Current Ollama evaluation config sets `OLLAMA_MAX_LOADED_MODELS=1`.

## What this survey does not establish

- Any model in this list runs on this host
- Any model emits OpenClaw-compatible tool calls
- Any model can drive `computer.act`
- Any vendor GUI score reproduces locally
- Redistribution of Qwen2.5-VL-3B upstream weights under Apache terms

## Sources

- [Qwen2.5-VL-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct)
- [Qwen2.5-VL-3B-Instruct LICENSE](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE)
- [qwen2.5vl:3b](https://ollama.com/library/qwen2.5vl:3b)
- [Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct)
- [qwen2.5vl:7b](https://ollama.com/library/qwen2.5vl:7b)
- [Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- [qwen3-vl:2b](https://ollama.com/library/qwen3-vl:2b)
- [qwen3-vl:4b](https://ollama.com/library/qwen3-vl:4b)
- [qwen3-vl:8b](https://ollama.com/library/qwen3-vl:8b)
- [gemma3:4b](https://ollama.com/library/gemma3:4b)
- [gemma3:12b](https://ollama.com/library/gemma3:12b)
- [Gemma Terms of Use](https://ai.google.dev/gemma/terms)
- [SmolVLM2-2.2B-Instruct](https://huggingface.co/HuggingFaceTB/SmolVLM2-2.2B-Instruct)
- [moondream](https://ollama.com/library/moondream)
- [moondream2](https://huggingface.co/vikhyatk/moondream2)
- [UI-TARS](https://github.com/bytedance/UI-TARS)
- [llama.cpp multimodal](https://github.com/ggml-org/llama.cpp/blob/master/docs/multimodal.md)
- [mlx-community Qwen2.5-VL-3B-Instruct-4bit](https://huggingface.co/mlx-community/Qwen2.5-VL-3B-Instruct-4bit)
- [mlx-community UI-TARS-1.5-7B-4bit](https://huggingface.co/mlx-community/UI-TARS-1.5-7B-4bit)
