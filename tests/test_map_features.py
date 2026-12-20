from test_workflow import Sandbox


class FeatureMap(Sandbox):
    def test_cross_stack(self):
        self.put("legacy.py", """raise RuntimeError()
@app.route('/ok')
def view(): pass
@app.post('/missing')
def add(): pass
@app.get('/dup')
def dup(): pass
def test_export_users(): pass
""")
        target = self.root.parent / "new"
        target.mkdir()
        (target / "routes.js").write_text("""// app.post('/missing', f)
app.get('/ok', f);
router.get('/dup', a);
router.get('/dup', b);
test('export users', f);
app.put(variable, f);
app.get('/extra', f);
/* test('fake',f) */
const s = "app.post('/missing', f)";
""")
        report = self.cli("map-features", "--target", str(target))
        rows = report["evidence"]["features"]
        self.assertEqual(rows["GET /ok"]["legacy"], ["legacy.py:2"])
        self.assertEqual(rows["GET /ok"]["status"], "MATCHED")
        self.assertEqual(rows["POST /missing"]["status"], "MISSING")
        self.assertEqual(rows["GET /dup"]["status"], "AMBIGUOUS")
        self.assertEqual(rows["GET /extra"]["status"], "ADDED")
        self.assertEqual(rows["test export users"]["status"], "MATCHED")
        self.assertNotIn("test fake", rows)
        self.assertEqual(report["evidence"]["UNVERIFIED"], ["target/routes.js:6"])

    def test_empty_and_overlap(self):
        self.cli("map-features", "--target", str(self.root), code=1)
        dest = self.root.parent / "other"
        dest.mkdir()
        self.assertEqual(self.cli("map-features", "--target", str(dest))["status"], "WARNING")

    def test_dynamic_options(self):
        self.put("routes.py", "@app.route('/private', **options)\ndef save(): pass")
        dest = self.root.parent / "new"
        dest.mkdir()
        ev = self.cli("map-features", "--target", str(dest))["evidence"]
        self.assertNotIn("GET /private", ev["features"])
        self.assertIn("legacy/routes.py:1", ev["UNVERIFIED"])
