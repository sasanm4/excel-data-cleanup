"""Synthetic sample tests for csv_cleaner."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from csv_cleaner import clean

class TestCleaner(unittest.TestCase):
    def test_removes_duplicates_and_trims(self):
        with tempfile.TemporaryDirectory() as d:
            src, dst = Path(d) / "in.csv", Path(d) / "out.csv"
            src.write_text("name,email\n Sample ,a@example.com\nSample,a@example.com\nOther,b@example.com\n")
            clean(str(src), str(dst))
            rows = list(csv.reader(open(dst)))
            self.assertEqual(rows, [["name", "email"], ["Sample", "a@example.com"], ["Other", "b@example.com"]])

if __name__ == "__main__":
    unittest.main()
