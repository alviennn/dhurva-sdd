import hashlib
from test_workflow import Sandbox


class Binding(Sandbox):
    def test_contract(self):
        src = self.put("a.py", "def calculate(): pass")
        sha = hashlib.sha256(src.read_bytes()).hexdigest()
        args = ["--file", "a.py", "--symbol", "a.py:calculate", "--expect", "a.py:" + sha,
                "--new", "b.py"]
        self.cli("bind", *args)
        src.write_text("def calculate(n): pass")
        self.cli("bind", *args, code=1)
        self.cli("bind", "--symbol", "a.py:missing", code=1)
        self.cli("bind", "--file", "missing.py", code=1)
        self.cli("bind", "--new", "a.py", code=1)
        self.cli("bind", "--file", "../outside", code=2)
        self.put("a.py", "def calculate(): pass")
        self.cli("bind", *args)

    def test_symlink(self):
        link = self.root / "link"
        try:
            link.symlink_to(self.root.parent, target_is_directory=True)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.cli("bind", "--new", "link/new.py", code=2)

    def test_preview(self):
        self.cli("preview", "--surface", "cli")
        self.cli("preview", "--surface", "tweak")
        self.cli("preview", "--surface", "web", code=1)
        self.put("DESIGN.md", "Hierarchy and spacing")
        self.put("screen.html", "<main>Agenda</main>")
        self.cli("preview", "--surface", "web", "--file", "DESIGN.md",
                 "--desktop", "screen.html", "--mobile", "screen.html", "--recovery", "screen.html")
