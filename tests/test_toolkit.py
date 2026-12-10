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
                (re.sub(r"\| done \|[^\n]+", "| done | |", original), "done requires"),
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

    def test_vault_closure(self):
        header = "| Bolt | Criteria | Status | Verification Evidence |\n| --- | --- | --- | --- |\n"
        with tempfile.TemporaryDirectory() as folder:
            project = Path(folder)
            vault = project / "docs/vault"
            vault.mkdir(parents=True)
            (vault / "INTENT.md").write_text("- AC-01 first\n- AC-02 second\n", encoding="utf-8")
            def check(flags, status, evidence):
                content = ("## Unit 1: Export\n" + header
                           + "| B1 | AC-01 | done | PASS: regression suite, 2 passed |\n"
                           + "## Unit 10: Import\n" + header
                           + f"| B2 | AC-02 | {status} | {evidence} |\n")
                (vault / "UNITS.md").write_text(content, encoding="utf-8")
                return subprocess.run([sys.executable, ROOT / "scripts/validate-vault.py", ".", *flags],
                                      cwd=project, capture_output=True, text=True)

            for flags, status, evidence, error in [
                ([], "todo", "", ""),
                (["--close"], "todo", "", "B2"),
                (["--close"], "in-progress", "PASS: contract test passed", "B2"),
                (["--close"], "done", "", "B2"),
                (["--close"], "done", "FAIL: tests failed", "B2"),
                (["--close"], "done", "tests failed", "B2"),
                (["--close"], "done", "PASS: <pending>", "B2"),
                (["--close"], "done", "PASS: regression suite, 3 passed", ""),
                (["--close", "--unit", "1"], "todo", "", ""),
                (["--close", "--unit", "10"], "todo", "", "B2"),
                (["--close", "--unit", "2"], "todo", "", "no Bolts"),
            ]:
                with self.subTest(flags=flags, status=status, evidence=evidence):
                    result = check(flags, status, evidence)
                    self.assertEqual(result.returncode, int(bool(error)), result.stderr)
                    self.assertIn(error, result.stderr)

    def test_document_links(self):
        docs = []
        generated = {".git", "node_modules", "__pycache__", "test-results", "playwright-report"}
        for directory, subdirs, files in os.walk(ROOT):
            subdirs[:] = [name for name in subdirs if name not in generated]
            docs.extend(Path(directory) / name for name in files if name.endswith(".md"))
        for doc in docs:
            markdown = doc.read_text(encoding="utf-8-sig")
            # CLI output examples can contain links to files created during a run.
            prose = re.sub(r"^`{3}[^\n]*\n.*?^`{3}[ \t]*$", "", markdown, flags=re.M | re.S)
            prose = re.sub(r"`[^`\n]*`", "", prose)
            for link in re.findall(r"\]\(([^)#\s]+)(?:#[^)]*)?\)", prose):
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
            shutil.copytree(EXAMPLE / "docs/vault", dest / "docs/vault", dirs_exist_ok=True)
            result = subprocess.run([sys.executable, ".sdd/validate-vault.py", "."],
                                    cwd=dest, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Vault structure OK", result.stdout)
            files = ["AGENTS.md", "CLAUDE.md", ".cursor/rules/sdd.mdc", ".github/copilot-instructions.md"]
            for name in files:
                self.assertTrue((dest / name).is_file())
                (dest / name).write_bytes(b"team instructions\r\n")
            subprocess.run(install, check=True)
            for name in files:
                self.assertEqual((dest / name).read_bytes(), b"team instructions\r\n")

    def test_global_validator_from_consumer(self):
        with tempfile.TemporaryDirectory() as folder:
            home = Path(folder) / "agent profile"
            consumer = Path(folder) / "application"
            shutil.copytree(EXAMPLE, consumer)
            if os.name == "nt":
                cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "RemoteSigned",
                       "-File", str(ROOT / "scripts/install.ps1"), "-Target", "all"]
                env = dict(os.environ, USERPROFILE=str(home))
            else:
                cmd = ["bash", str(ROOT / "scripts/install.sh"), "--target", "all"]
                env = dict(os.environ, HOME=str(home))
            subprocess.run(cmd, cwd=consumer, env=env, check=True, capture_output=True)
            for agent in (".codex", ".claude", ".gemini/config"):
                with self.subTest(agent=agent):
                    validator = home / agent / "skills/sdd-lifecycle/scripts/validate-vault.py"
                    result = subprocess.run([sys.executable, validator, "."], cwd=consumer,
                                            capture_output=True, text=True)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn("Vault structure OK", result.stdout)
