# Existing Ollama model metadata

**Observed:** 2026-12-25 20:49 America/New_York  
**Method:** on-disk manifests, config blobs, license files, templates, and GGUF headers.  
**Not done:** Ollama daemon start, `ollama list`, inference, or downloads.

Port `11434` was free. Models directory size: 7.7G.

## llama3.2:1b

- Manifest model digest size: 1,321,082,688 bytes
- Config: family `llama`, type `1.2B`, file type `Q8_0`
- GGUF name: `Llama 3.2 1B Instruct`
- Architecture: `llama`
- Context length: 131072
- File type code: 7
- License head: Llama 3.2 Community License Agreement
- Second license head: Llama 3.2 Acceptable Use Policy
- Template mentions tool calling
- No clip/vision GGUF keys found

## llama3.2:3b

- Manifest model digest size: 2,019,377,376 bytes
- Config: family `llama`, type `3.2B`, file type `Q4_K_M`
- GGUF name: `Llama 3.2 3B Instruct`
- Architecture: `llama`
- Context length: 131072
- File type code: 15
- License head: Llama 3.2 Community License Agreement
- Second license head: Llama 3.2 Acceptable Use Policy
- Template mentions tool calling
- No clip/vision GGUF keys found

## llama3.1:8b

- Manifest model digest size: 4,920,738,944 bytes
- Config: family `llama`, type `8.0B`, file type `Q4_K_M`
- GGUF name: `Meta Llama 3.1 8B Instruct`
- Architecture: `llama`
- Context length: 131072
- File type code: 15
- License field: `llama3.1`
- License head: Llama 3.1 Community License Agreement
- Template mentions tool calling
- No clip/vision GGUF keys found

Ollama config blobs also record `"architecture": "amd64"` and `"os": "linux"`. Those fields describe the Ollama image metadata, not the GGUF model architecture.

Runtime memory, tokens-per-second, and actual tool-call success remain unverified.
