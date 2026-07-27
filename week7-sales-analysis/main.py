import csv
from pathlib import Path
from typing import Any

from sales_analysis.analysis import compute_growth_rates, compute_sales_summary, customer_patterns
from sales_analysis.cleaning import clean_sales_data
from sales_analysis.data_loader import load_sales_data
from sales_analysis.reporting import generate_reports
from sales_analysis.visualization import save_charts


def write_rows_csv(rows: list[dict[str, Any]], path: Path) -> None:
    if not rows:
        return
    fieldnames = list(rows[0].keys())
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    data_path = base_dir / "data" / "sales_data.csv"
    output_dir = base_dir / "outputs"
    output_dir.mkdir(parents=True, exist_ok=True)

    sales_rows = load_sales_data(data_path)
    cleaned_rows = clean_sales_data(sales_rows)

    print("Dataset overview:")
    print(f"Loaded {len(sales_rows)} rows")
    print(f"Cleaned to {len(cleaned_rows)} rows")

    summary = compute_sales_summary(cleaned_rows)
    growth_rows = compute_growth_rates(cleaned_rows)
    customer_rows = customer_patterns(cleaned_rows)

    print("\nSales summary:")
    print(summary)
    print("\nGrowth rates:")
    print(growth_rows)
    print("\nCustomer patterns:")
    print(customer_rows[:5])

    save_charts(cleaned_rows, output_dir)
    generate_reports(cleaned_rows, summary, output_dir)

    write_rows_csv(cleaned_rows, output_dir / "cleaned_sales_data.csv")
    write_rows_csv(growth_rows, output_dir / "monthly_growth.csv")
    write_rows_csv(customer_rows, output_dir / "customer_patterns.csv")

    print(f"\nAnalysis completed. Outputs saved to {output_dir}")


if __name__ == "__main__":
    main()
