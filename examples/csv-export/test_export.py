import unittest
from export_csv import export_rows


class ExportTests(unittest.TestCase):
    rows = [("2026-01-01", "A"), ("2026-01-02", "B")]

    def test_existing_consumer(self):
        self.assertEqual(export_rows(self.rows), "date,label\r\n2026-01-01,A\r\n2026-01-02,B\r\n")

    def test_end_exclusive(self):
        self.assertEqual(export_rows(self.rows, "2026-01-01", "2026-01-02"), "date,label\r\n2026-01-01,A\r\n")

    def test_empty(self):
        self.assertEqual(export_rows(self.rows, "2027-01-01"), "date,label\r\n")
