from __future__ import annotations

from typing import List, Optional

from .expense import Expense


class ExpenseManager:
    def __init__(self, expenses: Optional[List[Expense]] = None):
        self.expenses: List[Expense] = expenses or []

    def add_expense(self, date: str, amount: float, category: str, description: str):
        expense = Expense(date=date, amount=amount, category=category, description=description)
        valid, message = expense.is_valid()
        if not valid:
            return False, message, None
        self.expenses.append(expense)
        return True, "Expense added successfully.", expense

    def remove_expense(self, expense_id: str) -> bool:
        for index, expense in enumerate(self.expenses):
            if expense.id == expense_id:
                del self.expenses[index]
                return True
        return False

    def search_expenses(self, query: str) -> List[Expense]:
        query = query.strip().lower()
        if not query:
            return list(self.expenses)
        return [
            expense
            for expense in self.expenses
            if query in expense.description.lower()
            or query in expense.category.lower()
            or query in expense.date
        ]

    def list_expenses(self) -> List[Expense]:
        return sorted(self.expenses, key=lambda item: item.date)
