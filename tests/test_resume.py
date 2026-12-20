import subprocess
from test_workflow import Sandbox


class Resume(Sandbox):
    def git(self, *args):
        return subprocess.check_output(["git", "-c", "user.name=Fixture", "-c",
            "user.email=test@example.org", *args], cwd=self.root, text=True).strip()

    def setUp(self):
        super().setUp()
        self.git("init", "-q")
        self.put("docs/vault/INTENT.md", "- [ ] AC-01 test")
        self.put("docs/vault/UNITS.md", "## Unit 1: A\n- **Files:** `a/`\n## Unit 2: B\n- **Files:** `b/`")
        self.put("a/f.py", "ok")
        self.put("a/g.py", "ok")
        self.git("add", ".")
        self.git("commit", "-qm", "start")

    def test_sync(self):
        base = self.git("rev-parse", "HEAD")
        self.git("mv", "a/f.py", "a/new.py")
        self.git("commit", "-qm", "rename")
        self.put("a/staged", "s")
        self.git("add", "a/staged")
        self.put("a/g.py", "changed")
        self.put("other.py")
        data = self.cli("sync", "--base", base)
        self.assertEqual(data["evidence"]["affected_units"], ["1"])
        self.assertEqual(data["evidence"]["unplanned_files"], ["other.py"])
        self.assertEqual(len(data["evidence"]["changed_files"]), 5)

    def test_checkpoint(self):
        args = ["--unit", "1", "--bolt", "B1", "--next", "verify", "--file", "a/f.py",
                "--revision", "3", "--proof", "test suite passed"]
        self.put("a/f.py", "unsaved")
        def state():
            return [self.git(*x) for x in [("rev-parse", "HEAD"), ("stash", "list"), ("diff", "--cached"), ("diff",)]]
        before = state()
        self.cli("checkpoint", *args)
        self.assertEqual(before, state())
        self.assertEqual(self.cli("resume", "--revision", "3")["next_step"], "verify")
        extra = self.put("a/new.py")
        self.cli("resume", code=1)
        extra.unlink()
        self.cli("resume", "--revision", "4", code=1)
        self.put("a/f.py", "changed")
        self.cli("resume", code=1)
        self.put("docs/vault/checkpoint.json", "{")
        self.cli("resume", code=2)
