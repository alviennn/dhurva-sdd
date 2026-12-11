import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from evaluate import DATA, TicketClassifier, load_splits, tokens


SCRIPT = Path(__file__).resolve().with_name("evaluate.py")


def run_candidate(candidate, cwd=None):
    return subprocess.run(
        [sys.executable, SCRIPT, "--candidate", candidate],
        cwd=cwd, capture_output=True, text=True, encoding="utf-8",
    )


class EvaluationTests(unittest.TestCase):
    def test_training_excludes_golden_only_terms(self):
        train, _ = load_splits(DATA)
        model = TicketClassifier(train)
        unseen = tokens("nominal terpotong dua kali")
        self.assertTrue(model.vocabulary.isdisjoint(unseen))
        self.assertEqual(model.predict(unseen), "akses")

    def test_reject_duplicate_id_and_normalized_text(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tickets.csv"
            for row in ["T01,golden,Aduan contoh,akses", "G09,golden,RESET SANDI AKUN!,akses"]:
                with self.subTest(row=row):
                    path.write_text(DATA.read_text(encoding="utf-8").rstrip() + "\n" + row + "\n", encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "duplicate"):
                        load_splits(path)

    def test_measured_candidate_beats_baseline(self):
        result = run_candidate("bayes")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertTrue(report["accepted"])
        self.assertEqual(report["correct_by_class"], {"akses": 4, "tagihan": 3})
        self.assertEqual(report["accuracy"], 0.875)
        self.assertEqual(report["gain"], 0.375)

    def test_majority_candidate_is_rejected(self):
        result = run_candidate("majority")
        self.assertEqual(result.returncode, 1, result.stderr)
        report = json.loads(result.stdout)
        self.assertFalse(report["accepted"])
        self.assertEqual(report["accuracy"], report["baseline_accuracy"])
        self.assertEqual(report["recall"]["tagihan"], 0)

    def test_reproduce_report_from_another_directory(self):
        first = run_candidate("bayes")
        with tempfile.TemporaryDirectory() as folder:
            second = run_candidate("bayes", cwd=folder)
        self.assertEqual((first.returncode, second.returncode), (0, 0))
        self.assertEqual(first.stdout, second.stdout)
