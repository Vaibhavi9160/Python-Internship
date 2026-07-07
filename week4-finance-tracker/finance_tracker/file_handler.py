import csv
import json
import os
from typing import List

from .expense import Expense


def save_expenses(expenses: List[Expense], filename: str = "data/expenses.json") -> None:
    payload = [
        {
            "id": expense.id,
            "date": expense.date,
            "amount": expense.amount,
            "category": expense.category,
            "description": expense.description,
        }
        for expense in expenses
    ]
    directory = os.path.dirname(filename)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(payload, file, indent=2)


def load_expenses(filename: str = "data/expenses.json") -> List[dict]:
    if not os.path.exists(filename):
        return []
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data if isinstance(data, list) else []


def backup_expenses(source_file: str = "data/expenses.json", backup_file: str = "data/backup/expenses_backup.json") -> None:
    if not os.path.exists(source_file):
        return
    os.makedirs(os.path.dirname(backup_file), exist_ok=True)
    with open(source_file, "r", encoding="utf-8") as src, open(backup_file, "w", encoding="utf-8") as backup:
        backup.write(src.read())


def export_to_csv(expenses: List[Expense], filename: str = "data/exports/expenses.csv") -> None:
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    with open(filename, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["id", "date", "amount", "category", "description"])
        writer.writeheader()
        for expense in expenses:
            writer.writerow(
                {
                    "id": expense.id,
                    "date": expense.date,
                    "amount": expense.amount,
                    "category": expense.category,
                    "description": expense.description,
                }
            )
