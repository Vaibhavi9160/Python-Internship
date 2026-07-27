import csv
from pathlib import Path
from typing import Any

try:
    from openpyxl import Workbook
except ImportError:  # pragma: no cover - fallback when openpyxl is unavailable
    Workbook = None


def format_currency(value: float) -> str:
    return f"${value:,.2f}"


def generate_reports(rows: list[dict[str, Any]], summary: dict[str, Any], output_dir: str | Path) -> None:
    """Export summary reports to CSV, Excel, and TXT."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    with (output_dir / "summary_report.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["metric", "value"])
        writer.writerow(["total_sales", summary["total_sales"]])
        writer.writerow(["average_order_value", summary["average_order_value"]])
        writer.writerow(["peak_region", summary["peak_region"]])
        writer.writerow(["total_orders", summary.get("total_orders", "")])
        writer.writerow(["unique_customers", summary.get("unique_customers", "")])
        writer.writerow(["unique_products", summary.get("unique_products", "")])

    if Workbook is not None:
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Summary"
        sheet.append(["metric", "value"])
        sheet.append(["total_sales", summary["total_sales"]])
        sheet.append(["average_order_value", summary["average_order_value"]])
        sheet.append(["peak_region", summary["peak_region"]])
        sheet.append(["total_orders", summary.get("total_orders", "")])
        sheet.append(["unique_customers", summary.get("unique_customers", "")])
        sheet.append(["unique_products", summary.get("unique_products", "")])
        workbook.save(output_dir / "summary_report.xlsx")

    with (output_dir / "executive_summary.txt").open("w", encoding="utf-8") as handle:
        handle.write("📊 SALES DATA ANALYSIS REPORT\n")
        handle.write("===============================\n\n")
        handle.write("📈 BASIC STATISTICS:\n")
        handle.write(f"- Total Sales: {format_currency(summary['total_sales'])}\n")
        handle.write(f"- Total Orders: {summary.get('total_orders', 0)}\n")
        handle.write(f"- Average Order Value: {format_currency(summary['average_order_value'])}\n")
        handle.write(f"- Unique Customers: {summary.get('unique_customers', 0)}\n")
        handle.write(f"- Unique Products: {summary.get('unique_products', 0)}\n\n")

        handle.write("🏆 TOP PRODUCT CATEGORIES:\n")
        for index, (category, amount) in enumerate(summary.get("top_categories", []), start=1):
            percent = (amount / summary["total_sales"] * 100) if summary["total_sales"] else 0.0
            handle.write(f"{index}. {category}: {format_currency(amount)} ({percent:.1f}%)\n")
        handle.write("\n")

        trends = summary.get("monthly_trends", {})
        handle.write("📅 MONTHLY TRENDS:\n")
        handle.write(f"- Highest Sales Month: {trends.get('highest_month', 'N/A')} ({format_currency(summary.get('monthly_sales', {}).get(trends.get('highest_month', ''), 0.0))})\n")
        handle.write(f"- Lowest Sales Month: {trends.get('lowest_month', 'N/A')} ({format_currency(summary.get('monthly_sales', {}).get(trends.get('lowest_month', ''), 0.0))})\n")
        handle.write(f"- Average Monthly Sales: {format_currency(trends.get('average_monthly_sales', 0.0))}\n")
        handle.write(f"- Best Growth Month: {trends.get('best_growth_month', 'N/A')} ({trends.get('best_growth_rate', 0.0):+.1f}%)\n\n")

        handle.write("👥 CUSTOMER INSIGHTS:\n")
        handle.write(f"- Repeat Customers: {summary.get('repeat_customers', 0)} ({summary.get('repeat_customer_rate', 0.0):.1f}%)\n")
        handle.write(f"- Average Customer Value: {format_currency(summary.get('average_customer_value', 0.0))}\n")
        handle.write(f"- Top 10% Customers Generate: {summary.get('top_10_percent_revenue_rate', 0.0):.1f}% of revenue\n\n")

        handle.write("💰 RECOMMENDATIONS:\n")
        handle.write(f"1. Focus marketing on {summary.get('top_categories', [['N/A']])[0][0] if summary.get('top_categories') else 'your top'} category\n")
        handle.write("2. Improve customer retention programs\n")
        handle.write("3. Consider seasonal promotions in Q4\n")
        handle.write("4. Expand product range in high-performing categories\n")
