# Phase 0B.6 host resource assessment

**Status:** recorded on 2026-12-26 America/New_York before and during the authorized `qwen3-vl:2b` evaluation.  
**Host:** Apple M2 Pro, 12 CPUs, macOS 26.5.1 (`25F80`).  
**Physical unified memory:** `hw.memsize` `17179869184` bytes, 16 GiB.  
**Rule:** unrelated user processes were left running. No process was terminated to recover memory.

## Pre-download sample

Recorded at `2026-12-26T10:01:49-05:00`, before the `qwen3-vl:2b` pull.

| Measurement | Value |
| --- | --- |
| System-wide memory free percentage | 47% |
| Swap | 7737.44 MB used / 9216.00 MB total |
| Disk available | 47 GiB on `/` |
| 1-minute load average | 9.36 |
| Loaded inference models | none (`ollama ps` empty) |
| Evaluation ports | 11434 and 18791 free at phase start |
| Isolation | `~/.openclaw` absent; `/Applications/OpenClaw.app` absent |

Swap was already above the Phase 0B.3 threshold of 6800 MB. Free memory stayed at 47%, so the combined abort rule did not trip. Disk and load stayed inside the existing abort bounds.

## Suitability decision before download

Existing abort criteria from Phase 0B.3 were reused:

1. System-wide memory free percentage below 15% on two consecutive samples at least 10 seconds apart.
2. Swap used exceeds 6800 MB **and** memory free percentage is below 20%.
3. 1-minute load average exceeds 40.
4. Available disk space falls below 10 GiB.
5. Loopback health unresponsive for more than 60 seconds.
6. More than one model loaded, or more than one inference request in flight.

Under those existing rules, the host was eligible for one small-model download and load. The 1.9 GB artifact fit the recorded disk. Memory pressure was already elevated because of swap, but free memory remained well above 20%. Unrelated processes were not terminated.

A second or larger model load was treated as unsuitable on this sample. `llama3.1:8b` stayed unloaded. No other vision model was downloaded.

## Samples during the authorized load

| Sample | Free memory | Swap used / total | Disk | Load | Loaded model |
| --- | --- | --- | --- | --- | --- |
| After download | 43% | 7705.44 / 9216 MB | 45 GiB | not recorded in that sample | none |
| Before first direct vision request | 44% | 7609.38 MB | 45 GiB | 3.03 | none recorded in the harness sample |
| After first inbox request and model load | 25% | 8996.50 MB | 44 GiB | 2.59 | `qwen3-vl:2b` only |
| Peak during 4096-token pass | 29% after inbox | 9351.19 MB | 44 GiB | 3.88 | `qwen3-vl:2b` only |
| Before OpenClaw image run | 27% | 9768.88 MB | 43 GiB | 3.93 | `qwen3-vl:2b`, 3.4 GB, 100% GPU, context 8192 |
| After OpenClaw image run | 28% | 10028.44 MB | 43 GiB | 9.37 | `qwen3-vl:2b` only |
| After agent-gate overflow | 28% | 10177.06 / 11264.00 MB | not re-sampled in that command | 5.69 | `qwen3-vl:2b` only |

After the first vision load, Ollama reported `qwen3-vl:2b` at 3433392928 bytes, digest `0635d9d857d497aeadba3d7d27485746c50554446f9f6ec01ef39788221adbe8`, 100% GPU, context 8192.

macOS increased the swap total during the evaluation: 9216 MB at the pre-download sample, 10240 MB after the 4096-token pass, and 11264 MB after the OpenClaw agent-gate turn. Swap used rose from about 7.7 GB before download to more than 10 GB after the OpenClaw checks. Free memory never fell below 24% in the recorded harness samples.

## Abort outcome

The existing abort criteria never triggered. Free memory stayed at or above 24%. The combined swap rule requires free memory below 20%. Load stayed below 40. Disk stayed above 10 GiB. Only one model was loaded at a time.

The host remained usable for the authorized single-model checks. The recorded swap growth shows that the existing combined rule is too weak for this machine while swap is already high.

## Stricter abort criteria proposed for later runs

Keep the existing Phase 0B.3 rules, and add:

1. Do not load any model, including a reload of the same model, when swap used is already above 6800 MB, unless a later approval explicitly accepts that starting condition.
2. Abort evaluation services if swap used exceeds 9000 MB, regardless of free-memory percentage.
3. Abort if the macOS swap total grows during a run.
4. Do not start a managed browser or native desktop companion while swap used is above 9000 MB.
5. Continue to leave unrelated user processes running.

These stricter rules were not applied retroactively to abort the already authorized 0B.6 checks. They are a proposal for any later approved run.

## What this assessment does not authorize

- Termination of unrelated processes
- A second concurrent model
- `llama3.1:8b`
- Additional model downloads
- Native-app installation or desktop permission grants
