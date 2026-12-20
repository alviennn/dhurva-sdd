import json
import sqlite3
from contextlib import closing
from test_workflow import Sandbox


class Migration(Sandbox):
    def setUp(self):
        super().setUp()
        self.db = self.root / "old.db"
        self.output = self.root.parent / "new.db"
        with closing(sqlite3.connect(self.db)) as db:
            db.executescript("""
                CREATE TABLE team(id INTEGER PRIMARY KEY, label TEXT UNIQUE);
                CREATE TABLE member(id INTEGER PRIMARY KEY, team_id REFERENCES team(id));
                INSERT INTO team VALUES(1,'private-sample');
                INSERT INTO member VALUES(2,1);
            """)
        self.plan = self.put("map.json", json.dumps({
            "tables": {"team": "groups"}, "columns": {"team": {"label": "name"}}
        }))
        self.args = ["--source", "old.db", "--target", str(self.output), "--mapping", "map.json"]

    def test_dry_run_apply_and_retry(self):
        before = self.db.read_bytes()
        r = self.cli("migrate-data", *self.args)
        self.assertFalse(self.output.exists())
        self.assertEqual(r["evidence"]["rows"]["groups"], 1)
        self.assertNotIn("private-sample", str(r))
        for _ in range(2):
            self.cli("migrate-data", *self.args, "--apply")
        with closing(sqlite3.connect(self.output)) as db:
            self.assertEqual(db.execute("SELECT name FROM groups").fetchall(), [("private-sample",)])
            self.assertEqual(db.execute("PRAGMA foreign_key_list(member)").fetchone()[2], "groups")
            self.assertFalse(db.execute("PRAGMA foreign_key_check").fetchall())
            db.execute("UPDATE groups SET name='different'")
            db.commit()
        old_output = self.output.read_bytes()
        self.cli("migrate-data", *self.args, "--apply", code=1)
        self.assertEqual(self.output.read_bytes(), old_output)
        self.assertEqual(before, self.db.read_bytes())

    def test_reject_and_recover(self):
        self.cli("migrate-data", *self.args, "--engine", "unknown", code=1)
        self.cli("migrate-data", "--source", "old.db", "--target", str(self.db), "--apply", code=1)
        before = self.db.read_bytes()
        for mapping in ({"columns":{"team":{"label":"id"}},"tables":{"team":"groups"}},
                        {"types":{"team.label":"INTEGER"}}, {"tables":{"bad":"x"}}):
            self.plan.write_text(json.dumps(mapping))
            self.cli("migrate-data", *self.args, "--apply", code=1)
            self.assertFalse(self.output.exists())
            self.assertEqual(before, self.db.read_bytes())
        self.plan.write_text("{}")
        self.cli("migrate-data", *self.args, "--apply")
        self.assertTrue(self.output.is_file())

    def test_orphans_block_publish(self):
        with closing(sqlite3.connect(self.db)) as db:
            db.execute("PRAGMA foreign_keys=OFF")
            db.execute("INSERT INTO member VALUES (5,404)")
            db.commit()
        self.cli("migrate-data", *self.args, "--apply", code=1)
        self.assertFalse(self.output.exists())

    def test_existing_target_storage_class_and_rowid(self):
        with closing(sqlite3.connect(self.db)) as db:
            db.executescript("CREATE TABLE untyped(v); INSERT INTO untyped(rowid,v) VALUES(5,1);")
        self.cli("migrate-data", *self.args, "--apply")
        for sql in ("UPDATE untyped SET v=1.0", "UPDATE untyped SET rowid=9,v=1"):
            with closing(sqlite3.connect(self.output)) as db:
                db.executescript(sql)
            self.cli("migrate-data", *self.args, "--apply", code=1)
