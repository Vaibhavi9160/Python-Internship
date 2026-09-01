from collections import defaultdict
from typing import Any


def compute_sales_summary(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute summary metrics for the sales dataset."""
    total_sales = sum(row["net_sales"] for row in rows)
    total_orders = len(rows)
    average_order_value = total_sales / total_orders if total_orders else 0

    category_totals: dict[str, float] = defaultdict(float)
    product_totals: dict[str, float] = defaultdict(float)
    monthly_totals: dict[str, float] = defaultdict(float)
    region_totals: dict[str, float] = defaultdict(float)
    customer_totals: dict[str, dict[str, Any]] = defaultdict(lambda: {"orders": set(), "spend": 0.0})

    unique_products: set[str] = set()

    for row in rows:
        category = row.get("product_category", "")
        product = row.get("product_name", "")
        month = row.get("order_month", "")
        region = row.get("region", "")
        customer_id = row.get("customer_id", "UNKNOWN")

        category_totals[category] += row["net_sales"]
        product_totals[product] += row["net_sales"]
        monthly_totals[month] += row["net_sales"]
        region_totals[region] += row["net_sales"]
        unique_products.add(product)

        customer_totals[customer_id]["orders"].add(row.get("order_id"))
        customer_totals[customer_id]["spend"] += row["net_sales"]

    sorted_customers = sorted(
        customer_totals.items(),
        key=lambda item: item[1]["spend"],
        reverse=True,
    )
    top_customer_count = max(1, round(len(sorted_customers) * 0.10)) if sorted_customers else 0
    top_customer_revenue = sum(item[1]["spend"] for item in sorted_customers[:top_customer_count])
    unique_customers = len(customer_totals)
    repeat_customers = sum(1 for data in customer_totals.values() if len(data["orders"]) > 1)

    monthly_trends: dict[str, Any] = {}
    if monthly_totals:
        ordered_months = sorted(monthly_totals)
        highest_month, _ = max(monthly_totals.items(), key=lambda item: item[1])
        lowest_month, _ = min(monthly_totals.items(), key=lambda item: item[1])
        average_monthly_sales = round(sum(monthly_totals.values()) / len(monthly_totals), 2)

        previous_value: float | None = None
        best_growth_month = ""
        best_growth_rate = float("-inf")
        for month in ordered_months:
            current_value = monthly_totals[month]
            if previous_value not in (None, 0):
                growth_rate = ((current_value - previous_value) / previous_value) * 100
                if growth_rate > best_growth_rate:
                    best_growth_rate = growth_rate
                    best_growth_month = month
            previous_value = current_value

        monthly_trends = {
            "highest_month": highest_month,
            "lowest_month": lowest_month,
            "average_monthly_sales": average_monthly_sales,
            "best_growth_month": best_growth_month,
            "best_growth_rate": round(best_growth_rate, 2) if best_growth_month else 0.0,
        }

    return {
        "total_sales": round(total_sales, 2),
        "total_orders": total_orders,
        "average_order_value": round(average_order_value, 2),
        "unique_customers": unique_customers,
        "unique_products": len(unique_products),
        "top_categories": sorted(category_totals.items(), key=lambda item: item[1], reverse=True)[:5],
        "top_products": sorted(product_totals.items(), key=lambda item: item[1], reverse=True)[:5],
        "monthly_sales": dict(sorted(monthly_totals.items())),
        "peak_region": max(region_totals.items(), key=lambda item: item[1])[0] if region_totals else "",
        "repeat_customers": repeat_customers,
        "repeat_customer_rate": round((repeat_customers / unique_customers) * 100, 2) if unique_customers else 0.0,
        "average_customer_value": round(total_sales / unique_customers, 2) if unique_customers else 0.0,
        "top_10_percent_revenue_rate": round((top_customer_revenue / total_sales) * 100, 2) if total_sales else 0.0,
        "monthly_trends": monthly_trends,
    }


def compute_growth_rates(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Calculate monthly growth rates."""
    monthly_totals: dict[str, float] = defaultdict(float)
    for row in rows:
        monthly_totals[row["order_month"]] += row["net_sales"]

    ordered_months = sorted(monthly_totals)
    growth_rows: list[dict[str, Any]] = []
    previous_value: float | None = None
    for month in ordered_months:
        current_value = monthly_totals[month]
        growth_rate = 0.0 if previous_value in (None, 0) else ((current_value - previous_value) / previous_value) * 100
        growth_rows.append({"order_month": month, "net_sales": round(current_value, 2), "growth_rate": round(growth_rate, 2)})
        previous_value = current_value
    return growth_rows


def customer_patterns(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Summarize purchase frequency by customer."""
    customers: dict[str, dict[str, Any]] = {}
    for row in rows:
        customer = customers.setdefault(
            row["customer_id"],
            {"customer_id": row["customer_id"], "orders": set(), "total_spend": 0.0},
        )
        customer["orders"].add(row["order_id"])
        customer["total_spend"] += row["net_sales"]

    customer_rows = [
        {"customer_id": customer_id, "orders": len(data["orders"]), "total_spend": round(data["total_spend"], 2)}
        for customer_id, data in customers.items()
    ]
    customer_rows.sort(key=lambda item: item["total_spend"], reverse=True)
    return customer_rows
