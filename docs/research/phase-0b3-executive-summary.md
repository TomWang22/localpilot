# Phase 0B.3 executive summary

**Status:** Phase 0B.3 executed on 2026-12-25 America/New_York. LocalPilot implementation remains out of scope. Phase 0B.4 research was recorded later; real-work experiment execution remains unauthorized.  
**Target:** OpenClaw `v2026.12.21` at `65b513ad40242d1357f02104f3d2a30d1681f6d6`.  
**Models:** existing `llama3.2:1b` and approved `llama3.2:3b`. `llama3.1:8b` stayed unloaded. No additional download.

Evidence is in `docs/research/phase-0b3-evidence/`. Companion records cover the model comparison, prompt architecture, tool calling, and resource observations.

## Answers

**Did the 3B model improve useful response quality?**  
Direct Ollama quality improved on several exact and structured tasks. Direct 3B produced exact invoice JSON, exact `Paris`, and the semantic word `Ready`. Direct 3B still failed the exact three-word instruction; the recorded reply was an unrelated refusal. Through live OpenClaw with the default Tool Search profile, 3B did not produce reliable orchestration. P2 and P7 ended in context overflow on both trials after repeated tool loops.

**Did prompt and tool injection degrade direct model behavior?**  
Yes. The first 1B C run injected the captured OpenClaw system prompt and omitted tool schemas because the reconstructed tools file was written after that run started. That prompt-only run still returned conversational text and emitted no structured tool calls. A later 1B C run with the captured prompt and reconstructed tools dropped harness semantic score from 33/36 to 12/36. Most replies became tool-shaped `dispatch_action` text. Direct 3B with the same class of prompt and tools emitted structured Tool Search calls on 36 of 42 turns and left 36 turns with empty visible content. Live OpenClaw D remained poor for both models. Complete tool disable restored useful conversation, especially for 3B.

**Did genuine bounded tool execution succeed?**  
Partially. Direct 3B emitted a valid structured `eval_lookup_code` call. The harness executed it and the follow-up used `CEDAR-OK`. Direct 1B emitted a structured call with the wrong argument shape and did not complete that lookup. OpenClaw 3B, with only `read` exposed and `tools.fs.workspaceOnly: true`, read `fixtures/invoice.txt` and replied `$42.00`. The same run denied an outside-workspace path. OpenClaw 1B issued genuine `read` calls and did not complete a successful fixture read. Tool-shaped assistant text was scored as text.

**Did the host remain operationally stable?**  
Yes, under the predefined abort criteria. Abort samples kept memory free at or above 23%. Swap used rose, and swap total grew during the run. The combined abort condition of swap above 6800 MB and free below 20% stayed unmet. Unrelated applications stayed running. After the original shutdown and after the later 1B C-tools verification run, ports `11434` and `18791` were free.

## Supported conclusions

- A larger Llama 3.2 model does not by itself repair OpenClaw orchestration on this host.
- Default Tool Search exposure is enough to make conversational 1B and 3B turns unreliable.
- Supported configuration can hide Tool Search. A further deny list can hide the remaining minimal tools. That combination restored useful conversation, especially for 3B.
- Narrow tool exposure improved 3B workspace reads relative to 1B. The workspace boundary denied an outside path at runtime for 3B.
- Unmatched direct requests and OpenClaw turns are different workloads. OpenClaw turns often made extra model calls.

## Uncertain or incomplete

- Condition C is a sanitized reconstruction. It is not a byte-identical OpenClaw Ollama wire payload.
- The first 1B C run is prompt-only. The completed 1B C-tools run is the matched tool-injection comparison.
- Packet-level offline isolation remains unproven. ClawHub catalog `saved_at` advanced to `2026-12-26T03:57:56.238Z`.
- 1B OpenClaw did not supply a valid outside `path`, so a runtime outside-path denial was not demonstrated for 1B.
- Harness scorers over-credited some P9b and P10 replies, and marked some tool-shaped P4 replies exact because they lacked a markdown fence. Raw outputs are the record.
- OpenClaw streaming time to first token was not instrumented.
- The 1B chat template text was not dumped in the 0B.3 identity file.

## Recommended next experiment

Keep `llama3.2:3b` and the existing loopback environment. Phase 0B.4 later replaced the next-step recommendation with capability research and a real-work evaluation proposal. Load `llama3.1:8b`, execute RW-01, or implement LocalPilot only after a new approval.
