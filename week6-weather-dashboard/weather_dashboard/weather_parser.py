from datetime import datetime
from typing import Any, Dict, List, Optional

CONDITION_ICONS = {
    "Clear": "☀️",
    "Clouds": "☁️",
    "Rain": "🌧️",
    "Drizzle": "🌦️",
    "Thunderstorm": "⛈️",
    "Snow": "❄️",
    "Mist": "🌫️",
    "Smoke": "💨",
    "Haze": "🌫️",
    "Fog": "🌫️",
    "Sand": "🏜️",
    "Dust": "🌬️",
    "Ash": "🌋",
    "Squall": "🌬️",
    "Tornado": "🌪️",
}


def format_timestamp(timestamp: int, timezone_offset: int = 0) -> str:
    dt = datetime.utcfromtimestamp(timestamp + timezone_offset)
    return dt.strftime("%Y-%m-%d %H:%M")


def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def parse_weather_main(data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    if not data:
        return None

    weather = data.get("weather", [{}])[0]
    main = data.get("main", {})
    wind = data.get("wind", {})
    sys = data.get("sys", {})

    return {
        "city": data.get("name", "Unknown"),
        "country": sys.get("country", ""),
        "description": weather.get("description", "Unknown").title(),
        "condition": weather.get("main", "Unknown"),
        "icon": CONDITION_ICONS.get(weather.get("main"), "🌈"),
        "temperature_c": main.get("temp"),
        "temperature_f": celsius_to_fahrenheit(main.get("temp", 0.0)),
        "humidity": main.get("humidity"),
        "wind_speed": wind.get("speed"),
        "feels_like_c": main.get("feels_like"),
        "feels_like_f": celsius_to_fahrenheit(main.get("feels_like", 0.0)),
        "pressure": main.get("pressure"),
        "sunrise": format_timestamp(sys.get("sunrise", 0), data.get("timezone", 0)),
        "sunset": format_timestamp(sys.get("sunset", 0), data.get("timezone", 0)),
        "timestamp": format_timestamp(data.get("dt", 0), data.get("timezone", 0)),
    }


def parse_forecast(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    if not data:
        return []

    timezone_offset = data.get("city", {}).get("timezone", 0)
    daily_summaries: Dict[str, Dict[str, Any]] = {}

    for item in data.get("list", []):
        timestamp = item.get("dt", 0)
        date_key = datetime.utcfromtimestamp(timestamp + timezone_offset).strftime("%Y-%m-%d")
        main = item.get("main", {})
        weather = item.get("weather", [{}])[0]

        daily = daily_summaries.setdefault(date_key, {
            "date": date_key,
            "high_c": main.get("temp_max", -100.0),
            "low_c": main.get("temp_min", 100.0),
            "conditions": [],
            "weather_main": weather.get("main", "Unknown"),
        })

        daily["high_c"] = max(daily["high_c"], main.get("temp_max", daily["high_c"]))
        daily["low_c"] = min(daily["low_c"], main.get("temp_min", daily["low_c"]))
        daily["conditions"].append(weather.get("main", "Unknown"))

    forecast: List[Dict[str, Any]] = []
    for summary in list(daily_summaries.values())[:5]:
        primary_condition = max(set(summary["conditions"]), key=summary["conditions"].count)
        forecast.append({
            "date": summary["date"],
            "high_c": summary["high_c"],
            "low_c": summary["low_c"],
            "high_f": celsius_to_fahrenheit(summary["high_c"]),
            "low_f": celsius_to_fahrenheit(summary["low_c"]),
            "condition": primary_condition,
            "icon": CONDITION_ICONS.get(primary_condition, "🌈"),
        })

    return forecast
