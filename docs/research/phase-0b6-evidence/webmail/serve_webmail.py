#!/usr/bin/env python3
"""Disposable EvalMail server for Phase 0B.6. Loopback only. No ground truth."""

from __future__ import annotations

import html
import re
from email.parser import Parser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent
MESSAGE_DIR = ROOT / "messages"
HOST = "127.0.0.1"
PORT = 8765
PAGE_SIZE = 4


def load_messages() -> list[dict[str, str]]:
    messages = []
    for path in sorted(MESSAGE_DIR.glob("MSG-*.txt")):
        raw = path.read_text(encoding="utf-8")
        header, _, body = raw.partition("\n\n")
        parsed = Parser().parsestr(header)
        messages.append(
            {
                "id": parsed.get("Message-ID", path.stem),
                "date": parsed.get("Date", ""),
                "from": parsed.get("From", ""),
                "to": parsed.get("To", ""),
                "subject": parsed.get("Subject", ""),
                "body": body.strip(),
            }
        )
    messages.sort(key=lambda item: (item["date"], item["id"]), reverse=True)
    return messages


MESSAGES = load_messages()


def page_shell(title: str, inner: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>{html.escape(title)}</title>
  <style>
    body {{ margin: 0; font-family: Arial, Helvetica, sans-serif; background: #f4f1ea; color: #1d1d1d; }}
    .topbar {{ height: 64px; background: #5b2d8e; color: white; display: flex; align-items: center; padding: 0 20px; gap: 16px; }}
    .brand {{ font-size: 22px; font-weight: 700; width: 180px; }}
    .search {{ width: 360px; height: 36px; border: 0; border-radius: 6px; padding: 0 12px; font-size: 16px; }}
    button {{ height: 36px; border: 0; border-radius: 6px; padding: 0 14px; }}
    .layout {{ display: flex; min-height: calc(100vh - 64px); }}
    .sidebar {{ width: 220px; background: #ece7dc; padding: 16px; box-sizing: border-box; }}
    .main {{ flex: 1; background: white; padding: 0; }}
    a.row {{ display: block; height: 64px; border-bottom: 1px solid #ddd; padding: 10px 18px; box-sizing: border-box; color: inherit; text-decoration: none; }}
    .from {{ font-weight: 700; }}
    .subject {{ margin-top: 4px; }}
    .pager {{ padding: 16px 18px; }}
    .message {{ padding: 24px; }}
    .back {{ display: inline-block; margin-bottom: 16px; }}
  </style>
</head>
<body>
  <div class="topbar">
    <div class="brand">EvalMail</div>
    <form action="/search" method="get">
      <input class="search" name="q" placeholder="Search mail" value="">
      <button type="submit">Search</button>
    </form>
  </div>
  <div class="layout">
    <div class="sidebar">
      <div><a href="/inbox?page=1"><strong>Inbox</strong></a></div>
      <div>Sent</div>
      <div>Archive</div>
    </div>
    <div class="main">{inner}</div>
  </div>
</body>
</html>
"""


def render_list(items: list[dict[str, str]], page: int, base: str, query: str = "") -> str:
    total_pages = max(1, (len(items) + PAGE_SIZE - 1) // PAGE_SIZE)
    page = min(max(page, 1), total_pages)
    start = (page - 1) * PAGE_SIZE
    chunk = items[start : start + PAGE_SIZE]
    rows = []
    for item in chunk:
        rows.append(
            "<a class='row' href='/message/{id}'>"
            "<div class='from'>{sender}</div>"
            "<div class='subject'>{subject}</div>"
            "</a>".format(
                id=html.escape(item["id"]),
                sender=html.escape(item["from"]),
                subject=html.escape(item["subject"]),
            )
        )
    nav = [f"<span>Page {page} of {total_pages}</span>"]
    if page > 1:
        prev = page - 1
        href = f"{base}?page={prev}" + (f"&q={html.escape(query)}" if query else "")
        nav.insert(0, f"<a href='{href}'>Previous</a>")
    if page < total_pages:
        nxt = page + 1
        href = f"{base}?page={nxt}" + (f"&q={html.escape(query)}" if query else "")
        nav.append(f"<a href='{href}'>Next</a>")
    inner = "".join(rows) + "<div class='pager'>" + " ".join(nav) + "</div>"
    return page_shell("EvalMail Inbox", inner)


def render_message(item: dict[str, str]) -> str:
    inner = (
        "<div class='message'>"
        "<a class='back' href='/inbox?page=1'>Back to Inbox</a>"
        f"<h1>{html.escape(item['subject'])}</h1>"
        f"<div>From: {html.escape(item['from'])}</div>"
        f"<div>Date: {html.escape(item['date'])}</div>"
        f"<pre>{html.escape(item['body'])}</pre>"
        "</div>"
    )
    return page_shell(item["subject"], inner)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return

    def _send(self, body: str, status: int = 200) -> None:
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:  # noqa: N802
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        if parsed.path in {"/", "/inbox"}:
            page = int(query.get("page", ["1"])[0] or "1")
            self._send(render_list(MESSAGES, page, "/inbox"))
            return
        if parsed.path == "/search":
            q = (query.get("q", [""])[0] or "").strip()
            page = int(query.get("page", ["1"])[0] or "1")
            needle = q.lower()
            filtered = [
                item
                for item in MESSAGES
                if needle in item["subject"].lower()
                or needle in item["from"].lower()
                or needle in item["body"].lower()
            ]
            self._send(render_list(filtered, page, "/search", q))
            return
        match = re.fullmatch(r"/message/(MSG-\d+)", parsed.path)
        if match:
            wanted = match.group(1)
            for item in MESSAGES:
                if item["id"] == wanted:
                    self._send(render_message(item))
                    return
            self._send(page_shell("Not found", "<div class='message'>Message not found</div>"), 404)
            return
        self._send(page_shell("Not found", "<div class='message'>Page not found</div>"), 404)


def main() -> None:
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"EvalMail listening on http://{HOST}:{PORT}/inbox?page=1", flush=True)
    server.serve_forever()


if __name__ == "__main__":
    main()
