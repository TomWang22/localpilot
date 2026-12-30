# Foundation model survey

**Phase:** 0A research only. No models were downloaded. No inference was run. No hardware recommendation is made.

## Scope

This survey identifies downloadable model families that could later be evaluated for LocalPilot. It does not select a winner. Licenses and capabilities below come from official model cards, repositories, or documentation fetched during Phase 0A, except where a claim is marked unverified.

## Distinctions

- **Foundation model training** produces or adapts a general model. LocalPilot Phase 0A does not start this work.
- **User workflow teaching** is the product problem: learn a procedure from explanation or demonstration, store it locally, practice under supervision, then execute after validation.
- These are not the same task. Demonstration learning must not be assumed to require fine-tuning.

## Capability groups

### General reasoning and tool-oriented chat models

Candidates with public downloadable weights:

| Model | Source | Notes from Phase 0A evidence |
| --- | --- | --- |
| Qwen3 | https://qwenlm.github.io/blog/qwen3/ | Official blog lists dense and MoE sizes from 0.6B to 235B, Apache 2.0, multilingual, thinking/non-thinking modes. Function calling is claimed by the publisher |
| Llama 3.1 8B Instruct | https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct | Public instruct model; gated acceptance may apply. License is Meta’s Llama license, not MIT |
| Gemma 3 12B IT | https://huggingface.co/google/gemma-3-12b-it | Public Hugging Face page; access is gated and subject to Gemma terms. Terms were not extracted from the model card fetch |
| DeepSeek-R1 | https://huggingface.co/deepseek-ai/DeepSeek-R1 | Reasoning model family; distilled Qwen/Llama variants exist. Specific distilled licenses vary and were not all inspected |

These models are reasoning/chat candidates. None was evaluated on LocalPilot tasks.

### Multimodal screenshot understanding

| Model | Source | Notes |
| --- | --- | --- |
| Qwen2.5-VL | https://qwen.ai/blog?id=qwen2.5-vl | Official blog describes document parsing, object grounding, agent/computer-use claims, and Apache-licensed 3B/7B/72B weights. 32B is described under the Qwen license |
| Qwen2.5-VL-7B-Instruct | https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct | Model card claims visual agent use for computers and phones, structured coordinate output, and Apache 2.0 |
| Gemma 3 | Hugging Face Gemma 3 card | Multimodal variants exist; license is Gemma terms, not Apache |

Screenshot understanding is necessary for LocalPilot’s visual awareness goal. Publisher claims are not LocalPilot results.

### GUI grounding

| Model | Source | Notes |
| --- | --- | --- |
| Jedi-7B-1080p | https://huggingface.co/xlangai/Jedi-7B-1080p | Fine-tuned from Qwen2.5-VL-7B-Instruct for computer-use grounding. Paper: arXiv:2505.13227 |
| GUI-Drag-7B / 3B | https://huggingface.co/osunlp/GUI-Drag-7B | Continual training from Jedi; model card marks Apache 2.0. Adds text-drag grounding claims |
| UI-TARS-1.5 | https://seed.bytedance.com/en/uitars | Publisher describes a computer-use model for local desktops. Weight availability, license, and local deployment constraints need a later dedicated fetch; Phase 0A did not download weights |

GUI grounding is a distinct capability from general visual chat. A later experiment should measure click/type grounding on the actual evaluation application rather than relying on leaderboard scores.

### Structured tool calling

OpenClaw already depends on provider-specific tool calling. Official OpenClaw docs warn that Ollama’s OpenAI-compatible `/v1` endpoint breaks tool calling, which is evidence that tool-call format compatibility is a real integration risk.

Qwen3 publisher materials claim function calling. LocalPilot should later verify tool-call validity, refusal behavior, and recovery on local runtimes such as Ollama, llama.cpp, LM Studio, or vLLM. Those runtimes are present as OpenClaw plugins; they were not run.

### Local embeddings

| Model | Source | Notes |
| --- | --- | --- |
| nomic-embed-text-v1.5 | https://huggingface.co/nomic-ai/nomic-embed-text-v1.5 | Hugging Face lists the model as 0.1B parameters. The model card reports 768 dimensions, Matryoshka truncation, 8192 context, and publisher MTEB scores. Instruction prefixes are required. The repository README metadata includes `license: apache-2.0` |

OpenClaw memory can use embeddings when configured. LocalPilot should later test local embedding generation without a hosted embedding API.

### Document and handwriting recognition

| System | Source | Notes |
| --- | --- | --- |
| PaddleOCR | https://www.paddleocr.ai/main/en/index.html | Open-source OCR and document-parsing toolkit. The fetched homepage describes PP-OCRv6, PP-StructureV3, and PaddleOCR-VL models for local-style deployment, and also advertises a hosted API. Handwriting support was not confirmed from that homepage fetch. Auction ETL documentation inspected in Phase 0A mentions OCR for some bill and screenshot workflows, but did not identify PaddleOCR as a named dependency in the inspected README and architecture files |
| Qwen2.5-VL | official Qwen blog | Claims document parsing including handwriting and tables |
| dots.ocr | fetched Hugging Face material during Phase 0A | Document OCR/VLM candidate; license and local packaging need a later check before reuse |

Handwriting recognition remains a later evaluation item. No OCR engine was installed or run in LocalPilot Phase 0A.

## Computer-use models and benchmarks

Relevant public work:

- **OSWorld** — desktop computer-use benchmark. Phase 0A search results identify OSWorld as a real-environment desktop benchmark with Ubuntu, Windows, and macOS tasks. The project site URL returned 404 during this investigation; the GitHub repository and later papers remain the intended sources for a follow-up fetch.
- **OSWorld-G / Jedi** — grounding dataset and models from the OSWorld authors.
- **UI-TARS** — ByteDance computer-use model and agent stack.
- **ScreenSpot / ScreenSpot-v2** — commonly cited GUI grounding benchmarks in the Jedi paper metadata.

These benchmarks are useful for later model screening. They are not a substitute for LocalPilot’s real-work evaluation on a dedicated test application.

## Local runtimes relevant to LocalPilot

OpenClaw source includes plugins for:

- Ollama
- LM Studio
- llama.cpp
- vLLM
- SGLang
- oMLX
- Apple Foundation Models

`extensions/onnx` is present, but its manifest registers a decision provider rather than a chat model.

LocalPilot has not chosen a runtime. A later experiment should compare local OpenAI-compatible and native APIs for:

- screenshot input
- tool-call validity
- embedding generation
- restart behavior
- LAN access without hardcoded addresses

## Hardware

No hardware purchase is recommended in Phase 0A. Model size, quantization, and runtime choice must wait for measured workloads.

## Open questions

- Which local models can reliably ground GUI actions on the evaluation application?
- Is a separate grounding model required, or can a general VLM suffice?
- Which licenses are compatible with a downloadable commercial product?
- How should LocalPilot store and serve models on a private network without a hardcoded host?
- What is the minimum OCR path for auction documents if a VLM is unavailable?
