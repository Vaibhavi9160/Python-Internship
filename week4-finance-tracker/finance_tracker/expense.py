from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class Expense:
    date: str
    amount: float
    category: str
    description: str
    id: str = field(default_factory=lambda: "")

    def __post_init__(self):
        self.date = self.date.strip()
        self.category = self.category.strip()
        self.description = self.description.strip()
        self.amount = float(self.amount)
        if not self.id:
            self.id = self._generate_id()

    def _generate_id(self) -> str:
        return f"exp-{abs(hash((self.date, self.amount, self.category, self.description))) % 1000000}"

    def is_valid(self) -> tuple[bool, str]:
        try:
            datetime.strptime(self.date, "%Y-%m-%d")
        except ValueError:
            return False, "Date must be in YYYY-MM-DD format."
        if self.amount <= 0:
            return False, "Amount must be greater than zero."
        if not self.category:
            return False, "Category cannot be empty."
        if not self.description:
            return False, "Description cannot be empty."
        return True, "Valid expense."
