"""Logical source-message discovery. TXT and EML copies are one message."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))


class LogicalMessageTests(unittest.TestCase):
    def test_txt_and_eml_copies_are_one_logical_message(self) -> None:
        from localpilot.logical_messages import discover_logical_messages

        tmp = Path(tempfile.mkdtemp())
        (tmp / "TASK-001.txt").write_text(
            "Identifier: TASK-001\nSample Person starts Monday.\n",
            encoding="utf-8",
        )
        (tmp / "TASK-001.eml").write_text(
            "X-LocalPilot-Id: TASK-001\n\nSample Person starts Monday.\n",
            encoding="utf-8",
        )
        (tmp / "TASK-002.txt").write_text(
            "Identifier: TASK-002\nNo employee record is attached.\n",
            encoding="utf-8",
        )
        messages = discover_logical_messages(tmp)
        self.assertEqual([item.identity for item in messages], ["TASK-001", "TASK-002"])
        self.assertEqual(messages[0].source_name, "TASK-001.txt")
        self.assertEqual(sorted(path.name for path in messages[0].paths), ["TASK-001.eml", "TASK-001.txt"])
        self.assertIn("Sample Person starts Monday.", messages[0].text)
        self.assertEqual(len(messages), 2)

    def test_discovery_does_not_include_answer_files(self) -> None:
        from localpilot.logical_messages import discover_logical_messages

        tmp = Path(tempfile.mkdtemp())
        (tmp / "TASK-001.txt").write_text("Identifier: TASK-001\nVisible source.\n", encoding="utf-8")
        (tmp / "expected-after-eval.json").write_text("{}\n", encoding="utf-8")
        messages = discover_logical_messages(tmp)
        self.assertEqual([item.identity for item in messages], ["TASK-001"])
        self.assertNotIn("expected-after-eval", messages[0].text)


if __name__ == "__main__":
    unittest.main()
