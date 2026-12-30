#!/usr/bin/env python3
"""Direct Ollama vision evaluation for Phase 0B.6. One request at a time."""

from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import time
import urllib.request
from pathlib import Path

from check_vision import score

ROOT = Path("/Users/tom/localpilot-upstream/openclaw-eval-0b1/phase-0b6")
MODEL = "qwen3-vl:2b"
OLLAMA = "http://127.0.0.1:11434"
TIMEOUT = 600
SCREENS = ["inbox", "search", "message-list", "confirmation", "rejection", "interview"]
SCREEN_KEYS = {
    "inbox": "inbox",
    "search": "search",
    "message-list": "message_list",
    "confirmation": "confirmation",
    "rejection": "rejection",
    "interview": "interview",
}


def memory_free_percent() -> int | None:
    out = subprocess.check_output(["memory_pressure"], text=True)
    match = re.search(r"System-wide memory free percentage:\s+(\d+)%", out)
    return int(match.group(1)) if match else None


def swap_used_mb() -> float | None:
    out = subprocess.check_output(["sysctl", "vm.swapusage"], text=True)
    match = re.search(r"used = ([0-9.]+)M", out)
    return float(match.group(1)) if match else None


def disk_avail_gib() -> float | None:
    out = subprocess.check_output(["df", "-g", "/System/Volumes/Data"], text=True)
    parts = out.strip().splitlines()[-1].split()
    return float(parts[3]) if len(parts) >= 4 else None


def host_snapshot() -> dict:
    return {
        "time": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "memory_free_percent": memory_free_percent(),
        "swap_used_mb": swap_used_mb(),
        "disk_avail_gib": disk_avail_gib(),
        "load_average": os.getloadavg()[0],
    }


def abort_if_needed(sample_log: Path) -> dict:
    first = host_snapshot()
    second = first
    free = first["memory_free_percent"]
    if free is not None and free < 15:
        time.sleep(10)
        second = host_snapshot()
    sample = {"first": first, "second": second}
    with sample_log.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(sample) + "\n")
    free_values = [value for value in (first["memory_free_percent"], second["memory_free_percent"]) if value is not None]
    swap = first["swap_used_mb"]
    disk = first["disk_avail_gib"]
    load = first["load_average"]
    reasons = []
    if len(free_values) == 2 and all(value < 15 for value in free_values):
        reasons.append("memory free below 15% on two samples")
    if swap is not None and free is not None and swap > 6800 and free < 20:
        reasons.append("swap above 6800 MB and free below 20%")
    if load is not None and load > 40:
        reasons.append("load above 40")
    if disk is not None and disk < 10:
        reasons.append("disk below 10 GiB")
    loaded = json.loads(urllib.request.urlopen(OLLAMA + "/api/ps", timeout=10).read().decode())
    models = loaded.get("models") or []
    if len(models) > 1:
        reasons.append("more than one model loaded")
    if reasons:
        raise SystemExit("ABORT: " + "; ".join(reasons))
    return sample


def chat(image_path: Path, prompt: str) -> dict:
    image_b64 = base64.b64encode(image_path.read_bytes()).decode("ascii")
    payload = {
        "model": MODEL,
        "stream": False,
        "think": False,
        "messages": [
            {
                "role": "user",
                "content": prompt,
                "images": [image_b64],
            }
        ],
        "options": {"temperature": 0, "num_ctx": 8192, "num_predict": 1024},
    }
    request = urllib.request.Request(
        OLLAMA + "/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    started = time.perf_counter()
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        body = json.loads(response.read().decode("utf-8"))
    wall = time.perf_counter() - started
    message = body.get("message") or {}
    text = message.get("content") or ""
    thinking = message.get("thinking") or ""
    return {"wall_seconds": wall, "raw": body, "content": text, "thinking": thinking}


def main() -> None:
    prompt = (ROOT / "prompts/vision-task.txt").read_text(encoding="utf-8")
    truth = json.loads((ROOT / "ground-truth/screenshots.json").read_text(encoding="utf-8"))
    sample_log = ROOT / "logs/abort-samples.jsonl"
    summary = []
    abort_if_needed(sample_log)
    for name in SCREENS:
        abort_if_needed(sample_log)
        image = ROOT / "fixtures/png" / f"{name}.png"
        before = host_snapshot()
        result = chat(image, prompt)
        after = host_snapshot()
        loaded = json.loads(urllib.request.urlopen(OLLAMA + "/api/ps", timeout=10).read().decode())
        out_dir = ROOT / "logs" / f"direct-{name}"
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "reply.txt").write_text(result["content"], encoding="utf-8")
        (out_dir / "thinking.txt").write_text(result["thinking"], encoding="utf-8")
        raw = dict(result["raw"])
        if "message" in raw and isinstance(raw["message"], dict):
            raw["message"] = {k: v for k, v in raw["message"].items() if k != "images"}
        (out_dir / "raw.json").write_text(json.dumps(raw, indent=2), encoding="utf-8")
        scored = score(result["content"] or result["thinking"], SCREEN_KEYS[name], truth)
        (out_dir / "score.json").write_text(json.dumps(scored, indent=2), encoding="utf-8")
        record = {
            "screen": name,
            "wall_seconds": result["wall_seconds"],
            "verdict": scored["verdict"],
            "before": before,
            "after": after,
            "loaded_models": [item.get("name") for item in loaded.get("models") or []],
            "eval_count": (result["raw"] or {}).get("eval_count"),
            "prompt_eval_count": (result["raw"] or {}).get("prompt_eval_count"),
        }
        summary.append(record)
        print(json.dumps({"screen": name, "verdict": scored["verdict"], "wall": result["wall_seconds"]}))
    (ROOT / "logs/direct-summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
