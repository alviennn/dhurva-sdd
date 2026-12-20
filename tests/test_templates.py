import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class DevelopmentTemplates(unittest.TestCase):
    def test_contract(self):
        guide = (ROOT / "skills/sdd-lifecycle/references/vault-templates.md").read_text(encoding="utf8")
        prd = (ROOT / "templates/PRD.md").read_text(encoding="utf8")
        self.assertEqual(re.findall(r"^## (\d+)\.", prd, re.M), list("123456"))
        self.assertIn(prd.strip(), guide)
        for key in ("context_source:", "prd_source:", "target_files:", "acceptance_test:",
                    "F-U-001", "OQ-FL-1", "D-001", "## Claims", "## Hard rules", "## Anchors"):
            self.assertIn(key, guide)
        def template(name):
            return guide.split("## `docs/vault/" + name + "`", 1)[1].split("```markdown\n", 1)[1].split("```", 1)[0]
        with tempfile.TemporaryDirectory() as tmp:
            vault = Path(tmp) / "docs/vault"
            (vault / "units").mkdir(parents=True)
            for name in ("UNITS.md", "units/U-001.md"):
                (vault / name).write_text(template(name), encoding="utf8")
            (vault / "INTENT.md").write_text("- [ ] AC-01 verify example", encoding="utf8")
            subprocess.run([sys.executable, ROOT / "scripts/validate-vault.py", tmp], check=True)
            unit = vault / "units/U-001.md"
            unit.write_text(unit.read_text(encoding="utf8").replace("| todo | pending |", "| done | PASS: fixture verified |"), encoding="utf8")
            subprocess.run([sys.executable, ROOT / "scripts/validate-vault.py", tmp,
                            "--close", "--unit", "U-001"], check=True)
