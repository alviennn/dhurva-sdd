import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "csv-export"


class ToolkitTests(unittest.TestCase):
    def test_vault(self):
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder) / "example"
            shutil.copytree(EXAMPLE, project)
            units = project / "docs/vault/UNITS.md"
            original = units.read_text(encoding="utf-8")
            cases = [
                (original, ""),
                (original.replace("AC-01 |", "AC-99 |"), "unknown AC"),
                (original.replace("AC-02, AC-03", "AC-02"), "AC-03: no Bolt"),
                (re.sub(r"done \| Revision 2[^\n]+", "done | |", original), "done requires"),
                (original.replace("| done |", "| maybe |"), "invalid status"),
            ]
            for content, error in cases:
                with self.subTest(error=error):
                    units.write_text(content, encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, ROOT / "scripts/validate-vault.py", project],
                        capture_output=True, text=True,
                    )
                    self.assertEqual(result.returncode, int(bool(error)), result.stderr)
                    self.assertIn(error, result.stderr)

    def test_document_links(self):
        for doc in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", doc.read_text(encoding="utf-8-sig")):
                if "://" not in link:
                    self.assertTrue((doc.parent / link).exists(), f"{doc}: {link}")

    def test_project_installer(self):
        if os.name == "nt":
            cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "RemoteSigned",
                   "-File", str(ROOT / "scripts/install.ps1")]
            target, project = "-Target", "-Project"
        else:
            cmd = ["bash", str(ROOT / "scripts/install.sh")]
            target, project = "--target", "--project"
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / "team project"
            invalid = subprocess.run(cmd + [target, "typo", project, str(dest)], capture_output=True)
            self.assertNotEqual(invalid.returncode, 0)
            self.assertFalse(dest.exists())
            install = cmd + [target, "none", project, str(dest)]
            subprocess.run(install, check=True)
            self.assertTrue((dest / "docs/vault").is_dir())
            files = ["AGENTS.md", "CLAUDE.md", ".cursor/rules/sdd.mdc", ".github/copilot-instructions.md"]
            for name in files:
                self.assertTrue((dest / name).is_file())
                (dest / name).write_bytes(b"team instructions\r\n")
            subprocess.run(install, check=True)
            for name in files:
                self.assertEqual((dest / name).read_bytes(), b"team instructions\r\n")
