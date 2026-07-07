import os
import sys
import unittest

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from finance_tracker.expense import Expense
from finance_tracker.reports import monthly_summary, text_visualization, trend_analysis


class TestReports(unittest.TestCase):
    def setUp(self):
        self.expenses = [
            Expense("2026-07-01", 40.0, "Food", "Dinner"),
            Expense("2026-07-05", 20.0, "Travel", "Taxi"),
            Expense("2026-06-15", 10.0, "Food", "Snack"),
        ]

    def test_monthly_summary(self):
        summary = monthly_summary(self.expenses, 2026, 7)
        self.assertEqual(summary["total"], 60.0)
        self.assertEqual(summary["count"], 2)

    def test_trend_analysis(self):
        analysis = trend_analysis(self.expenses, months=2)
        self.assertIn("2026-06", analysis)
        self.assertIn("2026-07", analysis)

    def test_text_visualization(self):
        visualization = text_visualization(self.expenses)
        self.assertIn("Food:", visualization)


if __name__ == "__main__":
    unittest.main()
