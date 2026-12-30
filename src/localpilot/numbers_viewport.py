"""Bring offscreen spreadsheet columns into the bound Numbers window."""

from __future__ import annotations

import subprocess


def desktop_bounds() -> tuple[int, int, int, int]:
    completed = subprocess.run(
        ["osascript", "-e", 'tell application "Finder" to get bounds of window of desktop'],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=30,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip() or "Desktop bounds could not be read.")
    parts = [int(item.strip()) for item in completed.stdout.split(",") if item.strip()]
    if len(parts) != 4:
        raise RuntimeError("Desktop bounds were incomplete.")
    return parts[0], parts[1], parts[2], parts[3]


def enlarge_numbers_window(*, title: str) -> None:
    left, top, right, bottom = desktop_bounds()
    # Leave the menu bar visible and keep the window on the current desktop.
    window_top = top + 25
    script = (
        'tell application "Numbers"\n'
        "  activate\n"
        f'  set matches to (every window whose name is "{title}")\n'
        "  if (count of matches) is not 1 then error \"Bound Numbers window was not unique.\"\n"
        f"  set bounds of item 1 of matches to {{{left}, {window_top}, {right}, {bottom}}}\n"
        "end tell\n"
    )
    completed = subprocess.run(
        ["osascript", "-e", script],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=30,
        check=False,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.strip() or "Numbers window could not be enlarged.")
