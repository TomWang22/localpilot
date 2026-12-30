"""Discover logical source messages. TXT and EML copies are one message."""

from __future__ import annotations

import email
import re
from dataclasses import dataclass
from email import policy
from pathlib import Path

from localpilot.extract import message_identity_from_source

X_ID_RE = re.compile(r"(?im)^X-LocalPilot-Id:\s*(\S+)\s*$")
SOURCE_SUFFIXES = {".txt", ".eml"}


@dataclass(frozen=True)
class LogicalMessage:
    identity: str
    source_name: str
    text: str
    paths: tuple[Path, ...]


def _read_eml(path: Path) -> str:
    raw = path.read_bytes()
    message = email.message_from_bytes(raw, policy=policy.default)
    body = message.get_body(preferencelist=("plain",))
    text = body.get_content() if body is not None else raw.decode("utf-8", errors="replace")
    headers = []
    identity = str(message.get("X-LocalPilot-Id") or "").strip()
    if identity:
        headers.append(f"Identifier: {identity}")
    for key in ("From", "To", "Date", "Subject"):
        value = str(message.get(key) or "").strip()
        if value:
            headers.append(f"{key}: {value}")
    return "\n".join(headers + ["", str(text).strip(), ""])


def _identity_for(path: Path, text: str) -> str:
    identity = message_identity_from_source(text)
    if identity:
        return identity
    match = X_ID_RE.search(text)
    if match:
        return match.group(1)
    return path.stem


def discover_logical_messages(directory: Path) -> list[LogicalMessage]:
    root = Path(directory)
    grouped: dict[str, list[Path]] = {}
    for path in sorted(root.iterdir()):
        if not path.is_file() or path.suffix.lower() not in SOURCE_SUFFIXES:
            continue
        grouped.setdefault(path.stem, []).append(path)
    messages: list[LogicalMessage] = []
    for stem in sorted(grouped):
        paths = tuple(sorted(grouped[stem], key=lambda item: (item.suffix.lower() != ".txt", item.name)))
        chosen = paths[0]
        if chosen.suffix.lower() == ".eml":
            text = _read_eml(chosen)
        else:
            text = chosen.read_text(encoding="utf-8")
        identity = _identity_for(chosen, text) or stem
        messages.append(
            LogicalMessage(
                identity=identity,
                source_name=chosen.name,
                text=text,
                paths=paths,
            )
        )
    return messages
