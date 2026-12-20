import json
import shutil
from test_workflow import Sandbox, ROOT


class Extensions(Sandbox):
    def test_index(self):
        self.put("a.py", "# def missing(): pass\ndef found(): pass")
        self.put("bad.py", "def ????")
        self.put("other.ts", "function other() {}")
        self.assertEqual(self.cli("index", "--file", "a.py")["evidence"]["a.py"], {"found": 2})
        self.cli("index", "--file", "bad.py", "--file", "other.ts", code=1)

    def test_memory(self):
        other = self.root.parent / "other" / self.root.name
        other.mkdir(parents=True)
        args = ["--key", "layout", "--value", "compact"]
        self.cli("remember", *args)
        self.assertEqual(self.cli("recall")["evidence"]["layout"], "compact")
        self.cli("promote", "--key", "layout", code=1)
        self.cli("promote", "--key", "layout", "--approve")
        orig = self.root
        self.root = other
        self.assertNotIn("layout", self.cli("recall")["evidence"])
        self.root = orig
        self.cli("undo", "--key", "layout")
        self.assertEqual(self.cli("recall")["evidence"]["layout"], "compact")

    def test_rebuild(self):
        target = self.root.parent / "replacement"
        target.mkdir()
        source = self.put("fixtures/output", "expected")
        dest = target / "fixtures"
        dest.mkdir()
        output = dest / "output"
        output.write_text("wrong")
        args = ["--file", "fixtures/output", "--target"]
        self.cli("parity", *args, str(self.root / "child"), code=1)
        self.cli("parity", *args, str(target), code=1)
        output.write_text("expected")
        self.cli("parity", *args, str(target))
        self.assertEqual(source.read_text(), "expected")

    def test_portable(self):
        dest = self.root.parent / "installed"
        shutil.copytree(ROOT / "skills/sdd-lifecycle", dest)
        self.cli("inspect", script=dest / "scripts/workflow.py")
