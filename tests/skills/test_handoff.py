"""Checks for the installed handoff skill contract."""

import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2] / "plugin/skills/handoff/SKILL.md"


class HandoffTests(unittest.TestCase):
    def test_writer_and_evidence(self):
        text = SKILL.read_text(encoding="utf-8")
        for field in ("goal", "done", "constraints", "permissions", "decisions", "assumptions",
                      "repository", "branch", "changes", "checks", "duties", "blockers",
                      "questions", "next_action", "graph_reentry"):
            with self.subTest(field=field):
                self.assertIn(f"`{field}`", text)
        for phrase in ("zygo handoff-file", "standard input", "session_id", "nonce", "private",
                       "evidence", "transcript", "secrets", "authority", "reentry",
                       "passed", "failed", "not run"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)

    def test_manual_and_optional_automatic_paths(self):
        text = " ".join(SKILL.read_text(encoding="utf-8").split())
        for phrase in ("/act101-skills:handoff", "lead", "threshold", "tool server",
                       "pending", "end the turn immediately", "manual", "rejected", "missing",
                       "Do not retry", "Do not use terminal automation", "/clear"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
