# Phase 0B.7 host resource assessment

**Status:** recorded on 2026-12-26 America/New_York during the authorized managed-browser evaluation.  
**Host:** Apple M2 Pro, 16 GiB unified memory.  
**Rule:** unrelated user processes stayed running, including the operator's already-open Google Chrome. That Chrome session was not attached.

## Samples

| Time | Free memory | Swap used / total | Notes |
| --- | --- | --- | --- |
| Start of phase, before services | 53% | 8200.81 / 9216 MB | Ports 11434, 18791, and 8765 free |
| Before managed-browser start | not re-sampled as percentage | 8184.81 / 9216 MB | Existing abort not tripped |
| Before agent turn, two samples | 43% then 44% | 8064.81 / 9216 MB | `llama3.2:3b` not yet loaded |
| After agent turn | 26% | 9544.75 / 10240 MB | Swap total grew; one model loaded |
| After shutdown | 56% | 9418.75 / 10240 MB | Evaluation ports free |

Disk stayed above 44 GiB. Load stayed far below 40. `llama3.1:8b` stayed unloaded. No model was downloaded.

## Abort decision

Existing Phase 0B.3 abort criteria were reused. They did not trip:

- free memory stayed above 15%
- the combined swap rule also requires free memory below 20%
- only one model was loaded

The stricter Phase 0B.6 proposals were not mandatory in this phase. After the agent turn they would have flagged swap used above 9000 MB and swap-total growth. No second model load was attempted.

## Operational note

The first Ollama start inherited the isolated evaluation home and saw an empty model store. That server was stopped. Ollama was restarted against the existing operator model store. No pull was issued.

## What this assessment does not authorize

- Termination of unrelated processes
- A second concurrent model
- `llama3.1:8b`
- Additional model downloads
- Personal browser attach
