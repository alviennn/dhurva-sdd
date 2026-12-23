import hashlib
from http.client import IncompleteRead
import io
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills/sdd-lifecycle/scripts"))
import dhurva


class DhurvaTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name) / "user home"
        self.home.mkdir()
        self.enter_patch(patch.object(Path, "home", return_value=self.home))
        self.files = {dhurva.CLI: Path(dhurva.__file__).read_bytes(), dhurva.RULE: b"rule"}
        self.files.update({f"skills/{s}/SKILL.md": b"v1" for s in dhurva.SKILLS})
        self.key = "skills/ponytail/SKILL.md"
        self.file = self.home / ".codex" / self.key
        self.requests = []
        self.network_fetch = dhurva.fetch
        self.enter_patch(patch.object(dhurva, "fetch", self.fetch))
        self.output = self.enter_patch(patch("sys.stdout", new_callable=io.StringIO))

    def enter_patch(self, mock):
        self.addCleanup(mock.stop)
        return mock.start()

    def fetch(self, url, **kwargs):
        self.requests.append(url)
        if url == dhurva.TREE:
            return json.dumps({"truncated": False, "tree": [
                {"path": name, "type": "blob", "mode": "100644", "size": len(data),
                 "sha": hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()}
                for name, data in self.files.items()]}).encode()
        return self.files[url.removeprefix(dhurva.RAW)]

    def cli(self, *args):
        self.output.seek(0)
        self.output.truncate()
        code = dhurva.main(list(args))
        return code, self.output.getvalue()

    def test_incremental(self):
        self.assertEqual(self.cli("install", "codex")[0], 0)
        self.files[self.key] = b"v2"
        self.requests.clear()
        self.assertEqual(self.cli("update")[0], 0)
        self.assertEqual(self.file.read_bytes(), b"v2")
        self.assertEqual(self.requests, [dhurva.TREE, dhurva.RAW + self.key])
        self.requests.clear()
        self.assertEqual(self.cli("update")[0], 0)
        self.assertEqual(self.requests, [dhurva.TREE])
        self.assertEqual(self.cli("add", "claude")[0], 0)
        self.assertIn("sudah terpasang", self.cli("add", "claude")[1])
        self.assertEqual((self.home / ".claude" / self.key).read_bytes(), b"v2")
        self.assertEqual(self.cli("doctor")[0], 0)
        self.file.unlink()
        self.assertNotEqual(self.cli("doctor")[0], 0)

    def test_notifications_and_offline(self):
        self.cli("install", "codex")
        self.files[self.key] = b"v2"
        self.requests.clear()
        with patch("time.time", return_value=dhurva.time.time() + 90000):
            self.assertIn("dhurva update", self.cli("version")[1])
            self.assertNotIn("dhurva update", self.cli("doctor")[1])
            self.assertEqual(self.requests, [dhurva.TREE])
            self.assertIn("dhurva update", self.cli("update", "--check")[1])
        self.assertEqual(self.file.read_bytes(), b"v1")
        with patch.object(dhurva, "fetch", side_effect=OSError("offline")):
            self.assertNotEqual(self.cli("update")[0], 0)
            self.assertEqual(self.cli("version")[0], 0)
        with patch.object(dhurva, "fetch", self.network_fetch), \
                patch("time.time", return_value=dhurva.time.time() + 180000), \
                patch.object(dhurva, "urlopen", side_effect=IncompleteRead(b"partial")):
            self.assertEqual(self.cli("doctor")[0], 0)
            self.assertNotEqual(self.cli("update", "--check")[0], 0)

    def test_cancel_and_existing_skill(self):
        with patch("builtins.input", return_value=""):
            self.assertEqual(self.cli("install")[0], 0)
        self.assertFalse(self.requests)
        old = self.home / ".codex" / dhurva.CLI
        old.parent.mkdir(parents=True)
        old.write_bytes(self.files[dhurva.CLI])
        self.assertEqual(self.cli("install", "codex")[0], 0)
        self.files[dhurva.CLI] += b"\n"
        self.assertEqual(self.cli("update")[0], 0)
        self.assertEqual(old.read_bytes(), self.files[dhurva.CLI])
        with patch("builtins.input", return_value="y"):
            self.cli("uninstall")
        self.assertTrue(old.exists())

    def test_write_failure(self):
        self.cli("install", "codex")
        before = self.cli("version")
        self.files[self.key] = b"v2"
        write = dhurva.write

        def fail_state(path, data):
            if path.name == "state.json":
                raise OSError("disk full")
            write(path, data)

        with patch.object(dhurva, "write", fail_state):
            self.assertNotEqual(self.cli("update")[0], 0)
        self.assertEqual(self.file.read_bytes(), b"v1")
        self.assertEqual(self.cli("version"), before)

    def test_real_package(self):
        self.files = {path.relative_to(ROOT).as_posix(): path.read_bytes()
                      for path in (ROOT / "skills").rglob("*")
                      if path.is_file() and "__pycache__" not in path.parts}
        self.files[dhurva.RULE] = (ROOT / dhurva.RULE).read_bytes()
        self.assertEqual(self.cli("install", "all")[0], 0)
        for agent in dhurva.AGENTS.values():
            root = self.home / Path(agent).parent
            for key, data in self.files.items():
                if key != dhurva.RULE:
                    self.assertEqual((root / key).read_bytes(), data)
        self.assertEqual(self.cli("doctor")[0], 0)
        self.assertNotIn("git clone", (ROOT / "README.md").read_text(encoding="utf-8"))

    def test_conflicts_and_uninstall(self):
        rule = self.home / ".codex/AGENTS.md"
        rule.parent.mkdir()
        rule.write_bytes(b"personal")
        self.cli("install", "all")
        self.file.write_bytes(b"custom")
        self.files[self.key] = b"v2"
        self.assertNotEqual(self.cli("update")[0], 0)
        self.assertEqual((self.home / ".claude" / self.key).read_bytes(), b"v1")
        with patch("builtins.input", return_value="n"):
            self.cli("uninstall")
        self.assertTrue((self.home / ".claude" / self.key).exists())
        with patch("builtins.input", return_value="y"):
            self.assertEqual(self.cli("uninstall")[0], 0)
        self.assertFalse((self.home / ".claude" / self.key).exists())
        self.assertEqual(self.file.read_bytes(), b"custom")
        self.assertEqual(rule.read_bytes(), b"personal")

    def test_launcher(self):
        with patch("builtins.input", return_value="1"):
            self.assertEqual(self.cli("install")[0], 0)
        launcher = self.home / ".local/bin" / ("dhurva.cmd" if os.name == "nt" else "dhurva")
        env = dict(os.environ, HOME=str(self.home), USERPROFILE=str(self.home))
        result = subprocess.run([str(launcher), "version"], cwd=self.home, env=env,
                                capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("codex", result.stdout)

    def test_readme_bootstrap(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        snippets = re.findall(r'^python3? -I -c "([^"]+)" install$', readme, re.M)
        self.assertEqual(len(snippets), 2)
        self.assertEqual(snippets[0], snippets[1])
        self.assertEqual(snippets[0], "from urllib.request import urlopen; "
                         f"exec(urlopen('{dhurva.RAW}{dhurva.CLI}', timeout=20).read())")

        def response(url, timeout):
            return io.BytesIO(self.fetch(url))

        with patch("urllib.request.urlopen", response), patch.object(sys, "argv", ["-c", "install"]), \
                patch("builtins.input", return_value="1"), self.assertRaises(SystemExit) as result:
            exec(snippets[0], {"__name__": "__main__"})
        self.assertEqual(result.exception.code, 0)
        self.assertEqual(self.file.read_bytes(), b"v1")

    def test_bad_payload(self):
        self.cli("install", "codex")
        self.files[self.key] = b"v2"
        tree = self.fetch(dhurva.TREE)
        with patch.object(dhurva, "fetch", side_effect=[tree, b"xx"]):
            self.assertNotEqual(self.cli("update")[0], 0)
        self.assertEqual(self.file.read_bytes(), b"v1")
