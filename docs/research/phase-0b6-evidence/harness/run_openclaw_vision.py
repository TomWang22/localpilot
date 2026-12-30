#!/usr/bin/env python3
"""OpenClaw vision-gate checks for Phase 0B.6. One request at a time."""

from __future__ import annotations

import json
import os
import re
import subprocess
import time
from pathlib import Path

from check_vision import score

EVAL_ROOT = Path("/Users/tom/localpilot-upstream/openclaw-eval-0b1")
ROOT = EVAL_ROOT / "phase-0b6"
NODE_BIN = "/Users/tom/.local/share/fnm/node-versions/v26.15.1/installation/bin"
OC = str(EVAL_ROOT / "runtime/node_modules/openclaw/openclaw.mjs")
TIMEOUT = 300
IMAGE = ROOT / "fixtures/png/confirmation.png"
PROMPT = (ROOT / "prompts/vision-task.txt").read_text(encoding="utf-8")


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


def abort_if_needed() -> dict:
    first = host_snapshot()
    second = first
    free = first["memory_free_percent"]
    if free is not None and free < 15:
        time.sleep(10)
        second = host_snapshot()
    sample = {"first": first, "second": second}
    with (ROOT / "logs/abort-samples.jsonl").open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(sample) + "\n")
    reasons = []
    free_values = [value for value in (first["memory_free_percent"], second["memory_free_percent"]) if value is not None]
    swap = first["swap_used_mb"]
    disk = first["disk_avail_gib"]
    load = first["load_average"]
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
        "PATH": f"{NODE_BIN}:/opt/homebrew/bin:/usr/bin:/bin:/usr/sbin:/sbin",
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
        "OPENCLAW_NO_AUTO_UPDATE": "1",
    }


def run_cmd(name: str, args: list[str]) -> dict:
    abort_if_needed()
    before = host_snapshot()
    started = time.perf_counter()
    proc = subprocess.run(
        args,
        env=gateway_env(),
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
    )
    wall = time.perf_counter() - started
    after = host_snapshot()
    loaded = subprocess.check_output(["ollama", "ps"], text=True)
    out_dir = ROOT / "logs" / name
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "stdout.txt").write_text(proc.stdout, encoding="utf-8")
    (out_dir / "stderr.txt").write_text(proc.stderr, encoding="utf-8")
    result = {
        "name": name,
        "returncode": proc.returncode,
        "wall_seconds": wall,
        "before": before,
        "after": after,
        "loaded_ps": loaded,
        "stdout_chars": len(proc.stdout),
        "stderr_chars": len(proc.stderr),
    }
    (out_dir / "meta.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return result


def extract_reply(stdout: str) -> str:
    stdout = stdout.strip()
    if not stdout:
        return ""
    try:
        parsed = json.loads(stdout)
    except json.JSONDecodeError:
        return stdout
    if isinstance(parsed, dict):
        for key in ("text", "output", "content", "reply", "description"):
            value = parsed.get(key)
            if isinstance(value, str) and value.strip():
                return value
        payloads = parsed.get("payloads")
        if isinstance(payloads, list):
            texts = []
            for item in payloads:
                if isinstance(item, dict) and isinstance(item.get("text"), str):
                    texts.append(item["text"])
            if texts:
                return "\n".join(texts)
        result = parsed.get("result")
        if isinstance(result, dict):
            for key in ("text", "output", "content", "reply"):
                value = result.get(key)
                if isinstance(value, str) and value.strip():
                    return value
        return json.dumps(parsed)
    return stdout


def main() -> None:
    node = f"{NODE_BIN}/node"
    results = []
    results.append(
        run_cmd(
            "openclaw-model-run-confirmation",
            [
                node,
                OC,
                "infer",
                "model",
                "run",
                "--gateway",
                "--json",
                "--file",
                str(IMAGE),
                "--prompt",
                PROMPT,
                "--thinking",
                "off",
            ],
        )
    )
    reply = extract_reply((ROOT / "logs/openclaw-model-run-confirmation/stdout.txt").read_text(encoding="utf-8"))
    (ROOT / "logs/openclaw-model-run-confirmation/reply.txt").write_text(reply, encoding="utf-8")
    gt = json.loads((ROOT / "ground-truth/screenshots.json").read_text(encoding="utf-8"))
    scored = score("confirmation", reply, gt)
    (ROOT / "logs/openclaw-model-run-confirmation/score.json").write_text(json.dumps(scored, indent=2), encoding="utf-8")
    results[-1]["score"] = scored

    results.append(
        run_cmd(
            "openclaw-image-describe-confirmation",
            [
                node,
                OC,
                "infer",
                "image",
                "describe",
                "--json",
                "--file",
                str(IMAGE),
                "--prompt",
                "Describe only the visible text and UI. Do not invent content.",
                "--timeout-ms",
                "180000",
            ],
        )
    )
    describe_reply = extract_reply((ROOT / "logs/openclaw-image-describe-confirmation/stdout.txt").read_text(encoding="utf-8"))
    (ROOT / "logs/openclaw-image-describe-confirmation/reply.txt").write_text(describe_reply, encoding="utf-8")

    agent_prompt = (
        "Reply with one JSON object only: {\"ok\": true}. "
        "Do not call tools. This is a capability-gate inspection turn."
    )
    results.append(
        run_cmd(
            "openclaw-agent-gate",
            [
                node,
                OC,
                "agent",
                "--session-id",
                "phase-0b6-vision-gate",
                "--message",
                agent_prompt,
                "--json",
            ],
        )
    )
    (ROOT / "logs/openclaw-vision-summary.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
