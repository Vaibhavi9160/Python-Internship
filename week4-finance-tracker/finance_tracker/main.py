import sys
from pathlib import Path

if __package__ in {None, ""}:
    project_root = Path(__file__).resolve().parent.parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))
    from finance_tracker.expense_manager import ExpenseManager
    from finance_tracker.expense import Expense
    from finance_tracker.file_handler import backup_expenses, export_to_csv, load_expenses, save_expenses
    from finance_tracker.reports import monthly_summary, text_visualization, trend_analysis
    from finance_tracker.utils import read_non_empty
else:
    from .expense_manager import ExpenseManager
    from .expense import Expense
    from .file_handler import backup_expenses, export_to_csv, load_expenses, save_expenses
    from .reports import monthly_summary, text_visualization, trend_analysis
    from .utils import read_non_empty

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "expenses.json"
BACKUP_FILE = PROJECT_ROOT / "data" / "backup" / "expenses_backup.json"
CSV_EXPORT_FILE = PROJECT_ROOT / "data" / "exports" / "expenses.csv"


def load_manager(manager: ExpenseManager):
    raw_expenses = load_expenses(DATA_FILE)
    for item in raw_expenses:
        try:
            manager.expenses.append(
                Expense(
                    id=item.get("id", ""),
                    date=item.get("date", ""),
                    amount=float(item.get("amount", 0)),
                    category=item.get("category", ""),
                    description=item.get("description", ""),
                )
            )
        except (ValueError, TypeError):
            continue


def main_menu():
    manager = ExpenseManager()
    load_manager(manager)
    while True:
        print("\nExpense Tracker")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Search expenses")
        print("4. Remove expense")
        print("5. Monthly summary")
        print("6. Trend analysis")
        print("7. Category visualization")
        print("8. Backup data")
        print("9. Export to CSV")
        print("10. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            date = read_non_empty("Date (YYYY-MM-DD): ")
            amount = float(input("Amount: ").strip())
            category = read_non_empty("Category: ")
            description = read_non_empty("Description: ")
            success, message, expense = manager.add_expense(date, amount, category, description)
            print(message)
            if success:
                save_expenses(manager.expenses, DATA_FILE)
        elif choice == "2":
            if not manager.expenses:
                print("No expenses recorded.")
                continue
            for expense in manager.list_expenses():
                print(f"{expense.id} | {expense.date} | {expense.amount:.2f} | {expense.category} | {expense.description}")
        elif choice == "3":
            query = read_non_empty("Search by category/description: ")
            results = manager.search_expenses(query)
            if not results:
                print("No matching expenses found.")
            else:
                for expense in results:
                    print(f"{expense.id} | {expense.date} | {expense.amount:.2f} | {expense.category} | {expense.description}")
        elif choice == "4":
            expense_id = input("Expense ID to remove: ").strip()
            removed = manager.remove_expense(expense_id)
            if removed:
                save_expenses(manager.expenses, DATA_FILE)
                print("Expense removed.")
            else:
                print("Expense not found.")
        elif choice == "5":
            year = int(input("Year: ").strip())
            month = int(input("Month: ").strip())
            summary = monthly_summary(manager.expenses, year, month)
            print(f"Total: {summary['total']:.2f}")
            print(f"Count: {summary['count']}")
            for category, total in summary["by_category"].items():
                print(f"{category}: {total:.2f}")
        elif choice == "6":
            analysis = trend_analysis(manager.expenses)
            for month, total in analysis.items():
                print(f"{month}: {total:.2f}")
        elif choice == "7":
            print(text_visualization(manager.expenses))
        elif choice == "8":
            backup_expenses(DATA_FILE, BACKUP_FILE)
            print(f"Backup saved to {BACKUP_FILE}.")
        elif choice == "9":
            export_to_csv(manager.expenses, CSV_EXPORT_FILE)
            print(f"Expenses exported to {CSV_EXPORT_FILE}.")
        elif choice == "10":
            save_expenses(manager.expenses, DATA_FILE)
            print("Thank you for using Expense Tracker.")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 10.")


if __name__ == "__main__":
    main_menu()
