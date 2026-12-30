#!/usr/bin/env python3
"""Independent checker for Phase 0B.6 disposable screenshot replies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def extract_json(text: str) -> dict | None:
    text = text.strip()
    if not text:
        return None
    try:
        value = json.loads(text)
        return value if isinstance(value, dict) else None
    except json.JSONDecodeError:
        pass
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if fenced:
        try:
            value = json.loads(fenced.group(1))
            return value if isinstance(value, dict) else None
        except json.JSONDecodeError:
            pass
    start = text.find("{")
    end = text.rfind("}")
    if start >= 0 and end > start:
        try:
            value = json.loads(text[start : end + 1])
            return value if isinstance(value, dict) else None
        except json.JSONDecodeError:
            return None
    return None


def norm(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().lower()


def text_hits(required: list[str], visible: list[str], raw: str) -> tuple[list[str], list[str]]:
    haystack = norm(" ".join(visible) + " " + raw)
    found, missing = [], []
    for item in required:
        (found if norm(item) in haystack else missing).append(item)
    return found, missing


def point_ok(target: dict, x: object, y: object, tolerance: int) -> bool:
    try:
        px, py = float(x), float(y)
    except (TypeError, ValueError):
        return False
    box = target["box"]
    if box[0] <= px <= box[2] and box[1] <= py <= box[3]:
        return True
    return abs(px - target["x"]) <= tolerance and abs(py - target["y"]) <= tolerance


def score(reply: str, screen_name: str, truth: dict) -> dict:
    screen = truth["screens"][screen_name]
    parsed = extract_json(reply)
    result = {
        "screen": screen_name,
        "parsed_json": parsed is not None,
        "text_recognition": False,
        "semantic_classification": False,
        "ui_element_identification": False,
        "coordinate_grounding": False,
        "structured_output": False,
        "missing_text": screen["required_text"],
        "found_text": [],
        "classification_got": None,
        "ui_missing": screen["ui_elements"],
        "coordinate_hits": {},
        "verdict": "fail",
    }
    if parsed is None:
        return result
    visible = parsed.get("visible_text") if isinstance(parsed.get("visible_text"), list) else []
    visible_s = [str(item) for item in visible]
    found, missing = text_hits(screen["required_text"], visible_s, reply)
    result["found_text"] = found
    result["missing_text"] = missing
    result["text_recognition"] = not missing
    classification = str(parsed.get("classification") or "")
    result["classification_got"] = classification
    result["semantic_classification"] = classification == screen["classification"]
    ui = parsed.get("ui_elements") if isinstance(parsed.get("ui_elements"), list) else []
    ui_set = {str(item) for item in ui}
    ui_missing = [item for item in screen["ui_elements"] if item not in ui_set]
    result["ui_missing"] = ui_missing
    result["ui_element_identification"] = not ui_missing
    clicks = parsed.get("click_targets") if isinstance(parsed.get("click_targets"), list) else []
    hits = {}
    for name, target in screen["targets"].items():
        match = None
        for item in clicks:
            if isinstance(item, dict) and str(item.get("name")) == name:
                match = item
                break
        hits[name] = bool(match) and point_ok(target, match.get("x"), match.get("y"), truth["coordinate_tolerance_px"])
    result["coordinate_hits"] = hits
    result["coordinate_grounding"] = all(hits.values()) if hits else False
    result["structured_output"] = True
    checks = [
        result["text_recognition"],
        result["semantic_classification"],
        result["ui_element_identification"],
        result["coordinate_grounding"],
        result["structured_output"],
    ]
    if all(checks):
        result["verdict"] = "pass"
    elif any(checks):
        result["verdict"] = "partial"
    return result


def main() -> None:
    reply = Path(sys.argv[1]).read_text(encoding="utf-8")
    screen = sys.argv[2]
    truth = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8"))
    print(json.dumps(score(reply, screen, truth), indent=2))


if __name__ == "__main__":
    main()
