from collections import defaultdict
from typing import List

from .expense import Expense


def monthly_summary(expenses: List[Expense], year: int, month: int) -> dict:
    filtered = [expense for expense in expenses if expense.date.startswith(f"{year:04d}-{month:02d}-")]
    total = sum(expense.amount for expense in filtered)
    return {
        "year": year,
        "month": month,
        "count": len(filtered),
        "total": round(total, 2),
        "by_category": _category_breakdown(filtered),
    }


def _category_breakdown(expenses: List[Expense]) -> dict:
    breakdown = defaultdict(float)
    for expense in expenses:
        breakdown[expense.category] += expense.amount
    return {category: round(total, 2) for category, total in sorted(breakdown.items())}


def trend_analysis(expenses: List[Expense], months: int = 6) -> dict:
    monthly_totals = defaultdict(float)
    for expense in expenses:
        year_month = expense.date[:7]
        monthly_totals[year_month] += expense.amount
    ordered = sorted(monthly_totals.items())[-months:]
    return {month: round(total, 2) for month, total in ordered}


def text_visualization(expenses: List[Expense], limit: int = 5) -> str:
    breakdown = _category_breakdown(expenses)
    if not breakdown:
        return "No expense data available."
    lines = []
    for category, total in sorted(breakdown.items(), key=lambda item: item[1], reverse=True)[:limit]:
        bar = "#" * max(1, int(total))
        lines.append(f"{category}: {bar} {total:.2f}")
    return "\n".join(lines)
