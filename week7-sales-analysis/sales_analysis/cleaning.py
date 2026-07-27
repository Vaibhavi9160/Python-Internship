from datetime import date
from typing import Any


def clean_sales_data(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Clean the sales dataset for analysis."""
    cleaned: list[dict[str, Any]] = []
    seen: set[tuple[Any, ...]] = set()

    for row in rows:
        cleaned_row = dict(row)
        cleaned_row["customer_id"] = cleaned_row.get("customer_id") or "UNKNOWN"
        cleaned_row["quantity"] = int(cleaned_row.get("quantity", 0) or 0)
        cleaned_row["unit_price"] = float(cleaned_row.get("unit_price", 0) or 0)
        cleaned_row["discount"] = float(cleaned_row.get("discount", 0) or 0)
        cleaned_row["product_category"] = str(cleaned_row.get("product_category", "")).strip()
        cleaned_row["region"] = str(cleaned_row.get("region", "")).strip()

        discount_amount = cleaned_row["quantity"] * cleaned_row["unit_price"] * cleaned_row["discount"]
        net_sales = cleaned_row["quantity"] * cleaned_row["unit_price"] - discount_amount

        cleaned_row["discount_amount"] = round(discount_amount, 2)
        cleaned_row["net_sales"] = round(net_sales, 2)
        if cleaned_row["order_date"] is not None:
            month = cleaned_row["order_date"].strftime("%Y-%m")
        else:
            month = "UNKNOWN"
        cleaned_row["order_month"] = month

        signature = (
            cleaned_row.get("order_id"),
            cleaned_row.get("order_date"),
            cleaned_row.get("customer_id"),
            cleaned_row.get("product_category"),
            cleaned_row.get("product_name"),
            cleaned_row.get("quantity"),
            cleaned_row.get("unit_price"),
            cleaned_row.get("region"),
            cleaned_row.get("country"),
            cleaned_row.get("discount"),
        )
        if signature not in seen:
            seen.add(signature)
            cleaned.append(cleaned_row)

    return cleaned
