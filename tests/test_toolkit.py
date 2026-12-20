import json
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
                        capture_output=True, text=True, encoding="utf-8",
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
                                      cwd=project, capture_output=True, text=True, encoding="utf-8")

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
            dest.mkdir()
            ignore = dest / ".gitignore"
            ignore.write_bytes(b"cache/")
            def git(*args):
                return subprocess.check_output(["git", *args], cwd=dest, text=True)
            git("init", "-q")
            subprocess.run(install, check=True)
            self.assertEqual(ignore.read_text().splitlines(), ["cache/", "/docs/"])
            (dest / "docs/private.md").write_text("local notes")
            self.assertEqual(git("check-ignore", "docs/private.md").strip(), "docs/private.md")
            self.assertTrue((dest / "docs/vault").is_dir())
            shutil.copytree(EXAMPLE / "docs/vault", dest / "docs/vault", dirs_exist_ok=True)
            result = subprocess.run([sys.executable, ".sdd/validate-vault.py", "."],
                                    cwd=dest, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Vault structure OK", result.stdout)
            routed = subprocess.run(
                [sys.executable, ".sdd/route_lane.py", "--task", "fix typo", "--files", "README.md", "--json"],
                cwd=dest, capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(routed.returncode, 0, routed.stderr)
            self.assertEqual(json.loads(routed.stdout)["lane"], "direct")
            files = ["AGENTS.md", "CLAUDE.md", ".cursor/rules/sdd.mdc", ".github/copilot-instructions.md"]
            for name in files:
                self.assertTrue((dest / name).is_file())
                (dest / name).write_bytes(b"team instructions\r\n")
            subprocess.run(install, check=True)
            self.assertEqual(ignore.read_text().splitlines().count("/docs/"), 1)
            git("add", "--all")
            self.assertEqual(git("ls-files", "docs"), "")
            git("add", "-f", "docs/private.md")
            index = git("ls-files", "--stage")
            rerun = subprocess.run(install, capture_output=True, text=True, check=True)
            self.assertIn("TRACKED_DOCS", rerun.stdout)
            self.assertEqual(index, git("ls-files", "--stage"))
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
                                            capture_output=True, text=True, encoding="utf-8")
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertIn("Vault structure OK", result.stdout)
                    router = home / agent / "skills/sdd-lifecycle/scripts/route_lane.py"
                    routed = subprocess.run([sys.executable, router, "--task", "migrate auth schema", "--json"],
                                            cwd=consumer, capture_output=True, text=True, encoding="utf-8")
                    self.assertEqual(routed.returncode, 0, routed.stderr)
                    self.assertEqual(json.loads(routed.stdout)["lane"], "guarded")

    def test_skill_line_budget_and_shell_lf(self):
        for skill_md in (ROOT / "skills").glob("*/SKILL.md"):
            lines = skill_md.read_text(encoding="utf-8-sig").splitlines()
            self.assertLessEqual(len(lines), 400, f"{skill_md} exceeds 400 lines ({len(lines)})")
        install_sh = (ROOT / "scripts/install.sh").read_bytes()
        self.assertNotIn(b"\r", install_sh, "scripts/install.sh must use pure LF line endings")

    def test_ui_review_survives_lane_selection(self):
        for lane, args in (("direct", ["--skip-spec"]), ("assisted", ["--risk", "medium"]),
                           ("guarded", ["--risk", "high"])):
            with self.subTest(lane=lane):
                result = subprocess.run(
                    [sys.executable, ROOT / "scripts/route_lane.py", "--task",
                     "rapikan tampilan UI halaman login", "--json", *args],
                    capture_output=True, text=True, check=True)
                decision = json.loads(result.stdout)
                self.assertEqual(decision["lane"], lane)
                self.assertIn("For visible UI", decision["next_step"])
                self.assertIn("UI quality gate", decision["next_step"])
        rule = (ROOT / "rules/GLOBAL_SDD.md").read_text(encoding="utf-8")
        self.assertIn("UI quality gate", rule)
        skill = (ROOT / "skills/sdd-lifecycle/SKILL.md").read_text(encoding="utf-8")
        gate = skill.split("## UI quality gate", 1)[1].split("\n## ", 1)[0]
        for token in ("antislop-ui", "design-taste-frontend", "frontend-design",
                      "visual-audit", "design-critique", "UNVERIFIED", "screenshots"):
            self.assertIn(token, gate)

    def test_route_lane_scenarios(self):
        scenarios_dir = ROOT / "tests/scenarios"
        for name in ("direct", "guarded", "brownfield-diff", "halt-recovery"):
            with self.subTest(scenario=name):
                scenario_dir = scenarios_dir / name
                expected = json.loads((scenario_dir / "expected.json").read_text(encoding="utf-8"))
                cmd = [
                    sys.executable,
                    str(ROOT / "scripts/route_lane.py"),
                    "--task", expected["task"],
                    "--prd", str(scenario_dir / "prd.md"),
                    "--json",
                ]
                if expected.get("files"):
                    cmd += ["--files", ",".join(expected["files"])]
                if expected.get("risk"):
                    cmd += ["--risk", expected["risk"]]
                result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
                self.assertEqual(result.returncode, 0, result.stderr)
                payload = json.loads(result.stdout)
                self.assertEqual(payload["lane"], expected["expected_lane"], payload)
                if "expected_vault_mode" in expected:
                    self.assertEqual(payload["vault_mode"], expected["expected_vault_mode"])
                if "expected_gates" in expected:
                    self.assertEqual(payload["gates"], expected["expected_gates"])

        skip = subprocess.run(
            [sys.executable, str(ROOT / "scripts/route_lane.py"),
             "--task", "migrate schema", "--skip-spec", "--json"],
            capture_output=True, text=True, encoding="utf-8",
        )
        self.assertEqual(skip.returncode, 0, skip.stderr)
        self.assertEqual(json.loads(skip.stdout)["lane"], "direct")

    def test_vault_diff_drift_and_incremental_sync(self):
        scenario = json.loads((ROOT / "tests/scenarios/brownfield-diff/expected.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as folder:
            repo = Path(folder) / "app"
            (repo / "src").mkdir(parents=True)
            (repo / "tests").mkdir(parents=True)
            (repo / "docs/vault").mkdir(parents=True)

            (repo / "src/résumé.py").write_text("def export(): return 'a'\n", encoding="utf-8")
            (repo / "src/import.py").write_text("def load(): return 'b'\n", encoding="utf-8")
            (repo / "src/billing.py").write_text("def charge(): return 1\n", encoding="utf-8")
            (repo / "tests/test_export.py").write_text("assert True\n", encoding="utf-8")
            (repo / "docs/vault/INTENT.md").write_text("- [x] AC-01 export\n- [x] AC-02 import\n", encoding="utf-8")
            (repo / "docs/vault/UNITS.md").write_text(
                "## Unit 1: CSV Export\n"
                "- **Files:** `src\\résumé.py`, `tests/test_export.py`\n\n"
                "| Bolt | Criteria | Status | Verification Evidence |\n"
                "| --- | --- | --- | --- |\n"
                "| B1 | AC-01 | done | PASS: export test 1 passed |\n\n"
                "## Unit 2: CSV Import\n"
                "- **Files:** `src/import.py`\n\n"
                "| Bolt | Criteria | Status | Verification Evidence |\n"
                "| --- | --- | --- | --- |\n"
                "| B2 | AC-02 | todo | - |\n",
                encoding="utf-8", newline="\r\n",
            )

            for git_cmd in (
                ["git", "init"],
                ["git", "config", "user.email", "ci@example.com"],
                ["git", "config", "user.name", "CI"],
                ["git", "add", "."],
                ["git", "commit", "-m", "init"],
            ):
                subprocess.run(git_cmd, cwd=repo, check=True, capture_output=True)

            # 1. Planned edit inside Unit 1 -> exit 0, incremental sync targets Unit 1 only
            (repo / "src/résumé.py").write_text("def export(): return 'filtered'\n", encoding="utf-8")
            planned = subprocess.run(
                [sys.executable, str(ROOT / "scripts/validate-vault.py"), ".", "--diff", "--json"],
                cwd=repo, capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(planned.returncode, 0, planned.stderr)
            planned_data = json.loads(planned.stdout)
            self.assertEqual(planned_data["diff"]["affected_units"], [scenario["planned_unit"]])
            self.assertEqual(planned_data["diff"]["unplanned_files"], [])
            self.assertEqual(planned_data["diff"]["changed_files"], ["src/résumé.py"])
            routed = subprocess.run(
                [sys.executable, ROOT / "scripts/route_lane.py", "--git-diff",
                 "--file", r".\src\résumé.py", "--json"],
                cwd=repo, capture_output=True, text=True, encoding="utf-8", check=True,
            )
            self.assertEqual(json.loads(routed.stdout)["file_count"], 1)

            # 2. Vault metadata edit alone does not cause drift
            (repo / "docs/vault/UNITS.md").write_text(
                (repo / "docs/vault/UNITS.md").read_text(encoding="utf-8") + "\n", encoding="utf-8"
            )
            meta_check = subprocess.run(
                [sys.executable, str(ROOT / "scripts/validate-vault.py"), ".", "--diff", "--json"],
                cwd=repo, capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(meta_check.returncode, 0, meta_check.stderr)

            # 3. Unplanned file edit -> exit 1 with DRIFT error
            (repo / scenario["unplanned_file"]).write_text("def charge(): return 2\n", encoding="utf-8")
            drifted = subprocess.run(
                [sys.executable, str(ROOT / "scripts/validate-vault.py"), ".", "--diff", "--json"],
                cwd=repo, capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(drifted.returncode, 1)
            drift_data = json.loads(drifted.stdout)
            self.assertIn(scenario["unplanned_file"], drift_data["diff"]["unplanned_files"])
            self.assertTrue(any("DRIFT:" in err for err in drift_data["errors"]))

            # 4. Scoped change folder (--change + --close + --diff)
            change_dir = repo / "docs/vault/changes/date-filter"
            change_dir.mkdir(parents=True)
            (change_dir / "spec.md").write_text("- [x] AC-01 filter\n", encoding="utf-8")
            (change_dir / "tasks.md").write_text(
                "## Unit 1: Date Filter\n"
                "| Bolt | Criteria | Files | Status | Verification Evidence |\n"
                "| --- | --- | --- | --- | --- |\n"
                "| B1 | AC-01 | `src/résumé.py`, `src/billing.py` | done | PASS: unit tests passed |\n",
                encoding="utf-8",
            )
            scoped = subprocess.run(
                [sys.executable, str(ROOT / "scripts/validate-vault.py"), ".", "--change", "date-filter", "--close", "--diff", "--json"],
                cwd=repo, capture_output=True, text=True, encoding="utf-8",
            )
            self.assertEqual(scoped.returncode, 0, scoped.stderr)
            self.assertEqual(json.loads(scoped.stdout)["diff"]["affected_units"], ["1"])

    def test_halt_recovery_scenario(self):
        prd_text = (ROOT / "tests/scenarios/halt-recovery/prd.md").read_text(encoding="utf-8")
        self.assertIn("- [ ] **Q1:**", prd_text)
        global_rule = (ROOT / "rules/GLOBAL_SDD.md").read_text(encoding="utf-8")
        skill_doc = (ROOT / "skills/sdd-lifecycle/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Mandatory Halt Protocol", global_rule)
        self.assertIn("Halt Protocol & Anti-Loop Recovery", skill_doc)
