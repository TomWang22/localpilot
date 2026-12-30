#!/usr/bin/env python3
"""Corrective direct vision pass with a larger generation budget. Same model and images."""

from __future__ import annotations

import json
from pathlib import Path

import run_vision
from check_vision import score

ROOT = Path("/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b6")


def chat(image_path: Path, prompt: str) -> dict:
    result = run_vision.chat(image_path, prompt)
    return result


def main() -> None:
    # Raise generation budget so a thinking-only truncation is distinguishable
    # from a completed structured reply. Model, images, and prompt stay the same.
    original = run_vision.chat

    def chat_4096(image_path: Path, prompt: str) -> dict:
        import base64
        import time
        import urllib.request

        image_b64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
        payload = {
            "model": run_vision.MODEL,
            "stream": False,
            "think": False,
            "messages": [{"role": "user", "content": prompt, "images": [image_b64]}],
            "options": {"temperature": 0, "num_ctx": 8192, "num_predict": 4096},
        }
        request = urllib.request.Request(
            run_vision.OLLAMA + "/api/chat",
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        started = time.perf_counter()
        with urllib.request.urlopen(request, timeout=run_vision.TIMEOUT) as response:
            body = json.loads(response.read().decode("utf-8"))
        wall = time.perf_counter() - started
        message = body.get("message") or {}
        return {
            "wall_seconds": wall,
            "raw": body,
            "content": message.get("content") or "",
            "thinking": message.get("thinking") or "",
        }

    prompt = (ROOT / "prompts/vision-task.txt").read_text(encoding="utf-8")
    truth = json.loads((ROOT / "ground-truth/screenshots.json").read_text(encoding="utf-8"))
    sample_log = ROOT / "logs/abort-samples.jsonl"
    summary = []
    run_vision.abort_if_needed(sample_log)
    for name in run_vision.SCREENS:
        run_vision.abort_if_needed(sample_log)
        image = ROOT / "fixtures/png" / f"{name}.png"
        before = run_vision.host_snapshot()
        result = chat_4096(image, prompt)
        after = run_vision.host_snapshot()
        loaded = json.loads(
            __import__("urllib.request").request.urlopen(run_vision.OLLAMA + "/api/ps", timeout=10).read().decode()
        )
        out_dir = ROOT / "logs" / f"direct-4096-{name}"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "reply.txt").write_text(result["content"], encoding="utf-8")
        (out_dir / "thinking.txt").write_text(result["thinking"], encoding="utf-8")
        raw = dict(result["raw"])
        (out_dir / "raw.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")
        scored = score(result["content"], run_vision.SCREEN_KEYS[name], truth)
        (out_dir / "score.json").write_text(json.dumps(scored, indent=2), encoding="utf-8")
        record = {
            "screen": name,
            "wall_seconds": result["wall_seconds"],
            "verdict": scored["verdict"],
            "content_chars": len(result["content"]),
            "thinking_chars": len(result["thinking"]),
            "done_reason": (result["raw"] or {}).get("done_reason"),
            "before": before,
            "after": after,
            "loaded_models": [item.get("name") for item in loaded.get("models") or []],
            "eval_count": (result["raw"] or {}).get("eval_count"),
            "prompt_eval_count": (result["raw"] or {}).get("prompt_eval_count"),
        }
        summary.append(record)
        print(json.dumps({k: record[k] for k in ("screen", "verdict", "wall_seconds", "content_chars", "done_reason")}))
    (ROOT / "logs/direct-4096-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    del original, chat


if __name__ == "__main__":
    main()
