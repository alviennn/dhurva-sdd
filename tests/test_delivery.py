import json
import hashlib
from test_workflow import Sandbox


class Delivery(Sandbox):
    def test_evidence(self):
        intent = self.put("docs/vault/INTENT.md", "- [ ] AC-01 one\n- [ ] AC-02 two")
        src = self.put("a.py", "pass")
        def row():
            return {"status": "PASS", "proof": "python -m unittest: 2 passed",
                    "files": {"a.py": hashlib.sha256(src.read_bytes()).hexdigest()}}
        data = {"revision": "3", "intent": hashlib.sha256(intent.read_bytes()).hexdigest(),
                "results": {"AC-01": row()}}
        def check(code):
            self.put("report.json", json.dumps(data))
            return self.cli("delivery", "--revision", "3", "--report", "report.json", code=code)
        check(1)
        data["results"]["AC-02"] = row()
        check(0)
        data["results"]["AC-02"]["status"] = "FAIL"
        check(1)
        data["results"]["AC-02"] = row()
        src.write_text("new")
        self.assertEqual(check(1)["evidence"]["AC-01"]["status"], "STALE")
        intent.write_text("- [ ] AC-01 changed")
        check(1)
