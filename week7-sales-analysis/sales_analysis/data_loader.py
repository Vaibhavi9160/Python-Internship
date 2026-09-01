import csv
from datetime import datetime
from pathlib import Path
from typing import Any


def load_sales_data(csv_path: str | Path) -> list[dict[str, Any]]:
    """Load sales data from a CSV file and parse dates into Python dates."""
    path = Path(csv_path)
    rows: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            parsed_row = dict(row)
            try:
                parsed_row["order_date"] = datetime.strptime(row["order_date"], "%Y-%m-%d").date()
            except ValueError:
                parsed_row["order_date"] = None
            parsed_row["quantity"] = int(parsed_row.get("quantity", 0) or 0)
            parsed_row["unit_price"] = float(parsed_row.get("unit_price", 0) or 0)
            parsed_row["discount"] = float(parsed_row.get("discount", 0) or 0)
            rows.append(parsed_row)
    return rows
