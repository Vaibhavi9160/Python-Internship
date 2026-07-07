import os
import sys
import unittest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from finance_tracker.expense import Expense


class TestExpense(unittest.TestCase):
    def test_valid_expense(self):
        expense = Expense("2026-07-01", 19.99, "Food", "Lunch")
        valid, message = expense.is_valid()
        self.assertTrue(valid)
        self.assertEqual(message, "Valid expense.")

    def test_invalid_date(self):
        expense = Expense("07/01/2026", 19.99, "Food", "Lunch")
        valid, message = expense.is_valid()
        self.assertFalse(valid)
        self.assertIn("YYYY-MM-DD", message)

    def test_invalid_amount(self):
        expense = Expense("2026-07-01", 0, "Food", "Lunch")
        valid, message = expense.is_valid()
        self.assertFalse(valid)
        self.assertIn("greater than zero", message)


if __name__ == "__main__":
    unittest.main()
