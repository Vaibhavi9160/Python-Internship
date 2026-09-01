import csv
import os
from pathlib import Path
from typing import List, Optional

from weather_api import WeatherAPI
from weather_display import display_current_weather, display_forecast, display_menu
from weather_parser import parse_forecast, parse_weather_main

BASE_DIR = Path(__file__).resolve().parent
DOTENV_PATH = BASE_DIR.parent / ".env"
FAVORITES_FILE = BASE_DIR / "favorites.txt"


def load_dotenv(dotenv_path: Path) -> None:
    if not dotenv_path.exists():
        return

    with dotenv_path.open("r", encoding="utf-8") as env_file:
        for line in env_file:
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue

            key, value = stripped.split("=", 1)
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            if key:
                os.environ.setdefault(key, value)


def load_api_key() -> Optional[str]:
    load_dotenv(dotenv_path=DOTENV_PATH)
    api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    if not api_key or api_key == "replace_with_your_real_openweather_api_key":
        return "replace_with_your_real_openweather_api_key"
    return api_key


def load_favorites() -> List[str]:
    if not FAVORITES_FILE.exists():
        return []
    with FAVORITES_FILE.open("r", encoding="utf-8") as handle:
        return [line.strip() for line in handle if line.strip()]


def save_favorite(city: str) -> None:
    favorites = load_favorites()
    if city not in favorites:
        with FAVORITES_FILE.open("a", encoding="utf-8") as handle:
            handle.write(f"{city}\n")


def export_to_csv(city: str, weather: dict, forecast: list, units: str) -> None:
    filename = BASE_DIR / f"weather_export_{city.replace(' ', '_')}.csv"
    label = "°C" if units == "C" else "°F"
    with filename.open("w", encoding="utf-8", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["City", city])
        writer.writerow(["Units", units])
        writer.writerow([])
        writer.writerow(["Current Weather"])
        writer.writerow(["Description", weather.get("description")])
        writer.writerow(["Temperature", f"{weather.get('temperature_c'):.1f}{label}"])
        writer.writerow(["Feels Like", f"{weather.get('feels_like_c'):.1f}{label}"])
        writer.writerow(["Humidity", weather.get("humidity")])
        writer.writerow(["Wind Speed", weather.get("wind_speed")])
        writer.writerow([])
        writer.writerow(["Forecast"])
        writer.writerow(["Date", "Condition", "High", "Low"])
        for day in forecast:
            high = day["high_c"] if units == "C" else day["high_f"]
            low = day["low_c"] if units == "C" else day["low_f"]
            writer.writerow([day["date"], day["condition"], f"{high:.1f}{label}", f"{low:.1f}{label}"])

    print(f"Exported weather data to {filename}")


def prompt_city(favorites: List[str]) -> str:
    if favorites:
        print("Saved cities:")
        for index, city in enumerate(favorites, start=1):
            print(f"{index}. {city}")
        print("0. Enter a new city")
        selection = input("Select a city or enter a number: ").strip()
        if selection.isdigit():
            index = int(selection)
            if 1 <= index <= len(favorites):
                return favorites[index - 1]
    return input("Enter city name: ").strip()


def main() -> None:
    api_key = load_api_key()
    if not api_key:
        print("Please add OPENWEATHER_API_KEY to the .env file.")
        return

    if api_key == "replace_with_your_real_openweather_api_key":
        print("No real OpenWeather key is configured, so live data is being fetched from Open-Meteo instead.")

    weather_api = WeatherAPI(api_key=api_key)
    units = "C"
    favorites = load_favorites()

    while True:
        display_menu(units, favorites)
        choice = input("Choose an option: ").strip()

        if choice == "1":
            city = prompt_city(favorites)
            if not city:
                print("City name cannot be blank.")
                continue

            current = weather_api.get_current_weather(city)
            forecast_data = weather_api.get_forecast(city)
            current_parsed = parse_weather_main(current) if current else None
            forecast_parsed = parse_forecast(forecast_data) if forecast_data else []

            if current_parsed:
                display_current_weather(current_parsed, units)
                display_forecast(forecast_parsed, units)
                save_favorite(city)
                favorites = load_favorites()
                if input("Export results to CSV? (y/N): ").strip().lower() == "y":
                    export_to_csv(city, current_parsed, forecast_parsed, units)

        elif choice == "2":
            if favorites:
                print("Favorite cities:")
                for city in favorites:
                    print(f"- {city}")
            else:
                print("No favorite cities saved yet.")

        elif choice == "3":
            units = "F" if units == "C" else "C"
            print(f"Units switched to {units}.")

        elif choice == "4":
            print("Run a search first to export current weather.")

        elif choice == "5":
            print("Help: search cities, toggle units, and export weather data.")
            print("Use saved cities or enter new names. API calls are cached for up to 10 minutes.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid selection. Please choose a number from the menu.")


if __name__ == "__main__":
    main()
