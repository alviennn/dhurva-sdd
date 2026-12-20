import unittest
from pathlib import Path


class Decisions(unittest.TestCase):
    def test_button_only(self):
        for name in ("rules/GLOBAL_SDD.md", "templates/AGENTS.md", "skills/sdd-lifecycle/SKILL.md"):
            text = (Path(__file__).resolve().parents[1] / name).read_text(encoding="utf8")
            self.assertIn("DECISION_PENDING", text, name)
            self.assertIn("request_user_input_async", text, name)
            self.assertNotIn("numbered options in chat", text, name)
            self.assertNotIn("Ask in plain text", text, name)
