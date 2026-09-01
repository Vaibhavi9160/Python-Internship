import os
import sys
import tempfile
import unittest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from finance_tracker.expense import Expense
from finance_tracker.file_handler import load_expenses, save_expenses


class TestFileHandler(unittest.TestCase):
    def test_save_and_load_expenses(self):
        expenses = [Expense("2026-07-01", 15.0, "Food", "Breakfast")]
        with tempfile.TemporaryDirectory() as tmp_dir:
            filename = os.path.join(tmp_dir, "expenses.json")
            save_expenses(expenses, filename)
            loaded = load_expenses(filename)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0]["category"], "Food")


if __name__ == "__main__":
    unittest.main()
