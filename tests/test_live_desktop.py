"""Live document open and Cua window identification."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from evaluation_mcp import LiveDesktop


class FakeAdapter:
    def __init__(self) -> None:
        self.calls: list[tuple[str, dict]] = []
        self.reply = '[{"app":"Numbers","pid":"9","window_id":"3","title":"Capability-Register"}]'
        self.error = False

    def handle(self, name: str, arguments: dict) -> str:
        self.calls.append((name, dict(arguments)))
        if self.error:
            return "outcome: not_started\nCapability manifest idle timeout exceeded.\n"
        return self.reply


class LiveDesktopTests(unittest.TestCase):
    def test_open_records_command_exit_status_and_stderr(self) -> None:
        recorded: dict[str, object] = {}

        def runner(argv: list[str]) -> tuple[int, str, str]:
            recorded["argv"] = list(argv)
            return 0, "", ""

        desktop = LiveDesktop(FakeAdapter(), "Numbers", runner=runner)
        desktop.open_document(Path("/tmp/authorized/Capability-Register.xlsx"))
        self.assertEqual(
            recorded["argv"],
            ["open", "-a", "Numbers", "/tmp/authorized/Capability-Register.xlsx"],
        )
        self.assertEqual(desktop.last_open["returncode"], 0)
        self.assertEqual(desktop.last_open["stderr"], "")
        self.assertEqual(
            desktop.last_open["command"],
            ["open", "-a", "Numbers", "/tmp/authorized/Capability-Register.xlsx"],
        )

    def test_failed_open_is_not_treated_as_success(self) -> None:
        def runner(argv: list[str]) -> tuple[int, str, str]:
            return 1, "", "Unable to find application named 'Numbers'"

        desktop = LiveDesktop(FakeAdapter(), "Numbers", runner=runner)
        with self.assertRaises(RuntimeError) as raised:
            desktop.open_document(Path("/tmp/authorized/Capability-Register.xlsx"))
        self.assertIn("Unable to find application named 'Numbers'", str(raised.exception))
        self.assertEqual(desktop.last_open["returncode"], 1)

    def test_list_windows_uses_adapter_and_does_not_call_system_events(self) -> None:
        adapter = FakeAdapter()
        desktop = LiveDesktop(adapter, "Numbers")
        windows = desktop.list_windows("Numbers")
        self.assertEqual(adapter.calls, [("list_windows", {"app": "Numbers"})])
        self.assertEqual(windows[0]["title"], "Capability-Register")

    def test_list_windows_raises_when_adapter_enumeration_fails(self) -> None:
        adapter = FakeAdapter()
        adapter.error = True
        desktop = LiveDesktop(adapter, "Numbers")
        with self.assertRaises(RuntimeError) as raised:
            desktop.list_windows("Numbers")
        self.assertIn("idle timeout", str(raised.exception))

    def test_open_wait_raises_when_window_enumeration_fails(self) -> None:
        adapter = FakeAdapter()
        adapter.error = True

        def runner(argv: list[str]) -> tuple[int, str, str]:
            return 0, "", ""

        desktop = LiveDesktop(adapter, "Numbers", runner=runner)
        with self.assertRaises(RuntimeError) as raised:
            desktop.open_document(Path("/tmp/authorized/Capability-Register.xlsx"))
        self.assertIn("idle timeout", str(raised.exception))
        self.assertEqual(desktop.last_open["returncode"], 0)
