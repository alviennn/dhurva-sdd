from test_workflow import Sandbox, ROOT
import subprocess
import os
import sys


class SplitPlan(Sandbox):
    def setUp(self):
        super().setUp()
        self.put("docs/vault/INTENT.md", "- AC-01 first\n- AC-02 other")
        self.index = self.put("docs/vault/UNITS.md", "<!-- sdd:units-v1 -->\n"
                              "[U-001](units/U-001.md)\n[U-002](units/U-002.md)")
        self.one = self.put("docs/vault/units/U-001.md", self.body(1))
        self.two = self.put("docs/vault/units/U-002.md", self.body(2))

    def body(self, n):
        return (f"## Unit {n}: Area {n}\n- **Files:** `src/{n}.py`\n"
                "| Bolt | Criteria | Status | Verification Evidence |\n"
                "| --- | --- | --- | --- |\n"
                f"| B{n}.1 | AC-0{n} | todo | pending |\n")

    def valid(self, expected):
        p = subprocess.run([sys.executable, ROOT / "scripts/validate-vault.py", self.root],
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, expected, p.stderr)

    def test_scoped_read(self):
        self.valid(0)
        self.two.write_bytes(b"\xff")
        for name in ("1", "U-001"):
            report = self.cli("unit", "--unit", name)
            self.assertIn("Area 1", report["evidence"]["body"])
            self.assertNotIn("Area 2", str(report))
        self.valid(1)
        self.cli("unit", "--unit", "../a", code=2)

    def test_inconsistent_index(self):
        self.two.write_text(self.body(1))
        self.valid(1)
        self.two.write_text(self.body(2))
        self.put("docs/vault/units/U-003.md", self.body(3))
        self.valid(1)
        self.index.write_text("<!-- sdd:units-v1 -->\n[U-001](../external.md)")
        self.valid(1)

    def test_legacy(self):
        self.index.write_text(self.body(1) + self.body(2))
        self.valid(0)
        report = self.cli("unit", "--unit", "2")
        self.assertNotIn("Area 1", str(report))

    def test_utf8_redirect(self):
        self.one.write_text(self.body(1) + "input → output", encoding="utf8")
        data = subprocess.check_output([sys.executable, ROOT / "scripts/workflow.py",
                                        "unit", self.root, "--unit", "1"],
                                       env=dict(os.environ, PYTHONIOENCODING="cp1252"))
        self.assertIn("input → output", data.decode("utf8"))
