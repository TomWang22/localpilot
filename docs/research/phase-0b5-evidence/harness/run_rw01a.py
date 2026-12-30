#!/usr/bin/env python3
"""Phase 0B.5 RW-01A comparative harness. Evaluation-only."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

from check_report import score

EVAL_ROOT = Path("/Users/tom/localpilot-upstream/openclaw-eval-0b1")
ROOT = EVAL_ROOT / "phase-0b5"
NODE_BIN = "/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC = str(EVAL_ROOT / "runtime/node_modules/openclaw/openclaw.mjs")
OLLAMA = "http://127.0.0.1:11434"
MODEL = "llama3.2:3b"
TIMEOUT = 600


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
    if reasons:
        raise SystemExit("ABORT: " + "; ".join(reasons))
    return sample


def gateway_env() -> dict[str, str]:
    token = (EVAL_ROOT / "secrets/gateway.token").read_text(encoding="utf-8").strip()
    return {
        "PATH": f"{NODE_BIN}:/opt/homebrew/bin:/usr/bin:/bin",
        "HOME": str(EVAL_ROOT / "home"),
        "USER": "tom",
        "OPENCLAW_HOME": str(EVAL_ROOT / "home"),
        "OPENCLAW_STATE_DIR": str(EVAL_ROOT / "state"),
        "OPENCLAW_CONFIG_PATH": str(EVAL_ROOT / "config/openclaw.json"),
        "OPENCLAW_WORKSPACE_DIR": str(EVAL_ROOT / "workspace"),
        "OPENCLAW_GATEWAY_PORT": "18791",
        "OPENCLAW_GATEWAY_TOKEN": token,
        "OPENCLAW_LOAD_SHELL_ENV": "0",
        "OLLAMA_HOST": "127.0.0.1:11434",
    }


def message_bundle(set_name: str) -> str:
    fixture_dir = ROOT / "fixtures" / set_name
    parts = []
    for path in sorted(fixture_dir.glob("MSG-*.txt")):
        parts.append(path.read_text(encoding="utf-8"))
    return "\n-----\n".join(parts)


def build_prompt(condition: str, set_name: str) -> str:
    rules = (ROOT / "prompts/task-rules.txt").read_text(encoding="utf-8")
    if condition in {"A0", "A1"}:
        return (
            rules
            + "\nThe messages are supplied below. Use only these messages.\n\n"
            + message_bundle(set_name)
        )
    if condition == "A2":
        return (
            rules
            + "\nThe messages are not pasted here. Read the exported message files in the "
            "workspace directory rw01a/. Each file is one message. Use only those files.\n"
        )
    raise SystemExit(f"unknown condition {condition}")


def run_direct(prompt: str) -> dict:
    payload = {
        "model": MODEL,
        "stream": False,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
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
    text = ((body.get("message") or {}).get("content")) or ""
    return {"wall_seconds": wall, "raw": body, "content": text, "tool_trace": []}


def run_openclaw(session_id: str, prompt: str) -> dict:
    started = time.perf_counter()
    proc = subprocess.run(
        [
            f"{NODE_BIN}/node",
            OC,
            "agent",
            "--session-id",
            session_id,
            "--message",
            prompt,
            "--json",
        ],
        env=gateway_env(),
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
    )
    wall = time.perf_counter() - started
    parsed = None
    try:
        parsed = json.loads(proc.stdout)
    except json.JSONDecodeError:
        parsed = None
    text = ""
    if isinstance(parsed, dict):
        payloads = (((parsed.get("result") or {}).get("payloads")) or [])
        if payloads:
            text = payloads[0].get("text") or ""
        elif parsed.get("error"):
            text = str(parsed.get("error"))
    return {
        "wall_seconds": wall,
        "exit_code": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "parsed": parsed,
        "content": text,
    }


def main() -> None:
    condition = sys.argv[1]
    set_name = sys.argv[2]
    log_dir = ROOT / "logs" / f"{condition}-{set_name}"
    log_dir.mkdir(parents=True, exist_ok=True)
    abort_if_needed(ROOT / "logs" / "abort-samples.jsonl")
    prompt = build_prompt(condition, set_name)
    (log_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
    before = host_snapshot()
    if condition == "A0":
        outcome = run_direct(prompt)
    else:
        outcome = run_openclaw(f"rw01a-{condition}-{set_name}-{int(time.time())}", prompt)
    after = host_snapshot()
    truth = json.loads((ROOT / "ground-truth" / f"{set_name}.json").read_text(encoding="utf-8"))
    scored = score(outcome.get("content") or "", truth, outcome.get("tool_trace") or [])
    record = {
        "condition": condition,
        "set": set_name,
        "model": MODEL,
        "before": before,
        "after": after,
        "outcome": outcome,
        "score": scored,
        "prompt_chars": len(prompt),
        "reply_chars": len(outcome.get("content") or ""),
    }
    (log_dir / "result.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    (log_dir / "reply.txt").write_text(outcome.get("content") or "", encoding="utf-8")
    (log_dir / "score.json").write_text(json.dumps(scored, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"condition": condition, "set": set_name, "verdict": scored.get("verdict"), "wall": outcome.get("wall_seconds"), "parsed": scored.get("parsed_json")}, indent=2))


if __name__ == "__main__":
    main()
