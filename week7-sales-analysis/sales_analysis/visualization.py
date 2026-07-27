from collections import defaultdict
from math import cos, pi, sin
from pathlib import Path
from typing import Any


def _write_svg(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")


def _build_line_chart(months: list[str], values: list[float]) -> str:
    width = 480
    height = 260
    padding = 40
    max_value = max(values) if values else 1
    min_value = 0

    points = []
    for index, value in enumerate(values):
        x = padding + (index / max(len(values) - 1, 1)) * (width - 2 * padding)
        y = height - padding - ((value - min_value) / max(max_value - min_value, 1)) * (height - 2 * padding)
        points.append((x, y))

    polyline = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<line x1="{padding}" y1="{height - padding}" x2="{width - padding}" y2="{height - padding}" stroke="black"/>'
        f'<line x1="{padding}" y1="{padding}" x2="{padding}" y2="{height - padding}" stroke="black"/>'
        f'<polyline fill="none" stroke="#1f77b4" stroke-width="3" points="{polyline}"/>'
        f'<text x="{width/2:.1f}" y="24" text-anchor="middle" font-size="18">Monthly Sales Trend</text>'
        + "".join(
            f'<text x="{padding + (index / max(len(values) - 1, 1)) * (width - 2 * padding):.1f}" y="{height - 12}" text-anchor="middle" font-size="12">{month}</text>'
            for index, month in enumerate(months)
        )
        + f'<text x="10" y="{height/2:.1f}" transform="rotate(-90 10 {height/2:.1f})" font-size="12">Net Sales</text></svg>'
    )


def _build_bar_chart(months: list[str], values: list[float]) -> str:
    width = 480
    height = 260
    padding = 40
    max_value = max(values) if values else 1
    bar_width = (width - 2 * padding) / max(len(values), 1)
    bars = []
    for index, value in enumerate(values):
        x = padding + index * bar_width
        bar_height = (value / max_value) * (height - 2 * padding)
        y = height - padding - bar_height
        bars.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_width - 8:.1f}" height="{bar_height:.1f}" fill="#2ca02c"/>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<line x1="{padding}" y1="{height - padding}" x2="{width - padding}" y2="{height - padding}" stroke="black"/>'
        f'<line x1="{padding}" y1="{padding}" x2="{padding}" y2="{height - padding}" stroke="black"/>'
        + "".join(bars)
        + f'<text x="{width/2:.1f}" y="24" text-anchor="middle" font-size="18">Monthly Sales Bar Chart</text></svg>'
    )


def _describe_arc(cx: float, cy: float, radius: float, start_angle: float, end_angle: float) -> str:
    start = (start_angle / 180 * pi, cx + cos(start_angle / 180 * pi) * radius, cy + sin(start_angle / 180 * pi) * radius)
    end = (end_angle / 180 * pi, cx + cos(end_angle / 180 * pi) * radius, cy + sin(end_angle / 180 * pi) * radius)
    large_arc = 1 if end_angle - start_angle > 180 else 0
    return (
        f'M {start[1]:.1f} {start[2]:.1f} '
        f'A {radius:.1f} {radius:.1f} 0 {large_arc} 1 {end[1]:.1f} {end[2]:.1f} Z'
    )


def _build_pie_chart(labels: list[str], values: list[float]) -> str:
    width = 420
    height = 320
    cx = width / 2
    cy = height / 2
    radius = 110
    total = sum(values)
    colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]

    start_angle = -90.0
    slices = []
    for idx, (label, value) in enumerate(zip(labels, values)):
        angle = (value / total) * 360 if total else 0
        end_angle = start_angle + angle
        slices.append(
            f'<path d="{_describe_arc(cx, cy, radius, start_angle, end_angle)}" fill="{colors[idx % len(colors)]}" stroke="white"/>'
            f'<text x="{cx + cos((start_angle + end_angle) / 2 / 180 * pi) * radius * 0.65:.1f}" y="{cy + sin((start_angle + end_angle) / 2 / 180 * pi) * radius * 0.65:.1f}" text-anchor="middle" font-size="12">{label}</text>'
        )
        start_angle = end_angle

    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">'
        f'<rect width="100%" height="100%" fill="white"/>'
        f'<circle cx="{cx}" cy="{cy}" r="{radius}" fill="none" stroke="lightgray"/>'
        + "".join(slices)
        + f'<text x="{width/2:.1f}" y="24" text-anchor="middle" font-size="18">Sales by Category</text></svg>'
    )


def save_charts(rows: list[dict[str, Any]], output_dir: str | Path) -> None:
    """Create and save sales analysis charts as SVG files."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    monthly_totals: dict[str, float] = defaultdict(float)
    category_totals: dict[str, float] = defaultdict(float)
    for row in rows:
        monthly_totals[row["order_month"]] += row["net_sales"]
        category_totals[row["product_category"]] += row["net_sales"]

    months = sorted(monthly_totals)
    values = [monthly_totals[month] for month in months]

    _write_svg(output_dir / "sales_trend.svg", _build_line_chart(months, values))
    _write_svg(output_dir / "sales_trend_bar.svg", _build_bar_chart(months, values))
    _write_svg(output_dir / "category_sales.svg", _build_pie_chart(list(category_totals.keys()), list(category_totals.values())))
