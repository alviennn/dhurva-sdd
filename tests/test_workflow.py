import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "scripts/workflow.py"


class Sandbox(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "sample project"
        self.root.mkdir()

    def put(self, path, content=""):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content, encoding="utf8")
        return dest

    def cli(self, action, *args, code=0, script=CLI):
        p = subprocess.run([sys.executable, script, action, self.root, "--json", *args],
                           capture_output=True, text=True, encoding="utf8")
        self.assertEqual(p.returncode, code, p.stderr + p.stdout)
        data = json.loads(p.stdout)
        self.assertEqual(data["version"], 1)
        self.assertTrue(data["next_step"])
        return data


class Inspection(Sandbox):
    def test_context(self):
        for path, kind in [("", "greenfield"), ("PRD.md", "greenfield"),
                           ("AGENTS.md", "greenfield"), ("package.json", "starterkit"),
                           ("src/main.js", "existing"), ("apps/shop/package.json", "hybrid")]:
            if path:
                self.put(path, "{}")
            self.assertEqual(self.cli("inspect")["evidence"]["kind"], kind)
        self.assertEqual(self.cli("inspect", "--task", "legacy rebuild")["evidence"]["kind"], "migration")
        for task in ("revamp perubahan techstack", "migrasi Laravel ke Next.js", "switch tech stack"):
            report = self.cli("inspect", "--task", task)["evidence"]
            self.assertEqual((report["kind"], report["lane"]), ("migration", "guarded"))
        self.assertNotEqual(self.cli("inspect", "--task", "revamp UI")["evidence"]["kind"], "migration")
        self.assertEqual(self.cli("inspect", "--task", "skip spec auth", "--risk", "high")["evidence"]["lane"], "guarded")

    def test_ambiguous(self):
        self.put("app.unknown")
        self.assertEqual(self.cli("inspect", code=1)["status"], "BLOCKED")

    def test_tools_and_patterns(self):
        self.put("src/components/Field.tsx", "export function Field() {}")
        self.put("src/page.tsx", "import {Field} from './components/Field'")
        before = list(self.root.rglob("*"))
        env = "SDD_TEST_SECRET"
        with patch.dict(os.environ, {env: "sentinel-value-for-privacy-test"}):
            report = self.cli("inspect", "--env", env, "--require", "git")
            self.assertNotIn(os.environ[env], json.dumps(report))
        self.assertEqual(report["status"], "READY")
        self.assertIn("src/components/Field.tsx", report["evidence"]["patterns"])
        self.assertEqual(report["evidence"]["callers"]["src/components/Field.tsx"], ["src/page.tsx"])
        self.assertEqual(self.cli("inspect", "--optional", "missing-xyz")["status"], "WARNING")
        self.assertEqual(self.cli("inspect", "--require", "missing-xyz", code=1)["status"], "BLOCKED")
        self.assertEqual(before, list(self.root.rglob("*")))
        (self.root / "src/components/Field.tsx").unlink()
        self.assertEqual(self.cli("inspect")["evidence"]["reuse"], "UNVERIFIED")
