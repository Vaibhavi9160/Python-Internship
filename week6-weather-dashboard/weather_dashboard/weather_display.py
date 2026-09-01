from typing import List, Dict

from rich.console import Console
from rich.table import Table
from rich.text import Text

console = Console()


def display_current_weather(weather: Dict[str, any], units: str) -> None:
    if not weather:
        console.print("[red]No weather data available.[/red]")
        return

    temp_value = weather["temperature_c"] if units == "C" else weather["temperature_f"]
    feels_value = weather["feels_like_c"] if units == "C" else weather["feels_like_f"]
    temp_label = "°C" if units == "C" else "°F"

    header = Text(f"{weather['icon']}  {weather['city']}, {weather['country']} ")
    header.stylize("bold cyan")
    console.print(header)
    console.print(f"{weather['description']}")
    console.print(f"Temperature: [bold yellow]{temp_value:.1f}{temp_label}[/bold yellow]")
    console.print(f"Feels like: [bold yellow]{feels_value:.1f}{temp_label}[/bold yellow]")
    console.print(f"Humidity: [bold green]{weather['humidity']}%[/bold green]")
    console.print(f"Wind: [bold blue]{weather['wind_speed']} m/s[/bold blue]")
    console.print(f"Pressure: [bold magenta]{weather['pressure']} hPa[/bold magenta]")
    console.print(f"Sunrise: [bold]{weather['sunrise']}[/bold]  Sunset: [bold]{weather['sunset']}[/bold]")
    console.print(f"Updated: [dim]{weather['timestamp']}[/dim]")


def display_forecast(forecast: List[Dict[str, any]], units: str) -> None:
    if not forecast:
        console.print("[red]No forecast data available.[/red]")
        return

    table = Table(title="5-Day Forecast", show_lines=True)
    table.add_column("Date", style="bold cyan")
    table.add_column("Condition", style="bold yellow")
    table.add_column("High", justify="right", style="red")
    table.add_column("Low", justify="right", style="blue")

    for day in forecast:
        high = day["high_c"] if units == "C" else day["high_f"]
        low = day["low_c"] if units == "C" else day["low_f"]
        label = "°C" if units == "C" else "°F"
        table.add_row(
            day["date"],
            f"{day['icon']} {day['condition']}",
            f"{high:.1f}{label}",
            f"{low:.1f}{label}",
        )

    console.print(table)


def display_menu(units: str, favorites: List[str]) -> None:
    console.print("\n[bold cyan]Weather Dashboard[/bold cyan]")
    console.print("1. Search city weather")
    console.print("2. Show favorite cities")
    console.print("3. Toggle units (C/F)")
    console.print("4. Export current weather to CSV")
    console.print("5. Help")
    console.print("6. Quit")
    console.print(f"Current units: [bold]{units}[/bold]")
    console.print(f"Favorites: [bold]{', '.join(favorites) if favorites else 'None'}[/bold]")
