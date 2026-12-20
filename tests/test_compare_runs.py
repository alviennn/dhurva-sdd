import json
import sys
import os
from unittest.mock import patch
from runpy import run_path
from test_workflow import ROOT, Sandbox


class Compare(Sandbox):
    def setUp(self):
        super().setUp()
        target = self.root.parent / "new project"
        target.mkdir()
        program = """import sys, json, time, os
from pathlib import Path
case = json.load(sys.stdin)
assert 'PRIVATE_ENV_TEST' not in os.environ
print('hidden-diagnostic', file=sys.stderr)
if case == 'fail': sys.exit(5)
if case == 'timeout': time.sleep(8)
if case == 'mismatch': print(Path.cwd().name)
if case == 'same':
    here = Path.cwd()
    (here/'ready').touch()
    other = here.parent / ('new project' if here.name == 'sample project' else 'sample project')
    for _ in range(100):
        if (other/'ready').exists(): break
        time.sleep(.01)
    else: sys.exit(7)
    time.sleep(.1)
print('sensitive-output')
"""
        self.put("test app.py", program)
        (target / "test app.py").write_text(program)
        cmd = json.dumps([sys.executable, "test app.py"])
        self.args = ["--target", str(target), "--legacy-cmd", cmd, "--candidate-cmd", cmd,
                     "--cases", "cases.json", "--timeout", "2"]

    def test_parallel(self):
        self.put("cases.json", json.dumps({"example":"same"}))
        self.cli("compare-runs", *self.args, code=1)
        self.assertFalse((self.root / "ready").exists())
        with patch.dict(os.environ, PRIVATE_ENV_TEST="private"):
            report = self.cli("compare-runs", *self.args, "--approve")
        self.assertEqual(report["evidence"]["example"]["status"], "PASS")
        self.assertGreater(report["evidence"]["example"]["overlap_ms"], 0)
        self.assertNotIn("sensitive-output", str(report))

    def test_no_overlap(self):
        verdict = run_path(str(ROOT / "skills/sdd-lifecycle/scripts/compare_runs.py"))["verdict"]
        self.assertEqual(verdict(("OK", 0, 1, b"x"), ("OK", 2, 3, b"x"), 0), "NO_OVERLAP")

    def test_nonzero_timeout_and_diff(self):
        self.put("cases.json", json.dumps({"A":"mismatch", "B":"fail", "C":"timeout"}))
        rows = self.cli("compare-runs", *self.args, "--approve", code=1)["evidence"]
        self.assertEqual([rows[x]["status"] for x in "ABC"], ["MISMATCH", "ERROR", "TIMEOUT"])
        self.assertNotIn("hidden-diagnostic", str(rows))
