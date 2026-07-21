import json
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

import requests

CACHE_DIR = Path("weather_cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)


@dataclass
class WeatherAPI:
    api_key: str
    base_url: str = "http://api.openweathermap.org/data/2.5"
    cache_duration: int = 600

    def _get_cached_data(self, cache_key: str) -> Optional[Dict[str, Any]]:
        cache_file = CACHE_DIR / f"{cache_key}.json"
        if cache_file.exists():
            if time.time() - cache_file.stat().st_mtime < self.cache_duration:
                try:
                    with cache_file.open("r", encoding="utf-8") as handle:
                        return json.load(handle)
                except (json.JSONDecodeError, OSError):
                    return None
        return None

    def _save_to_cache(self, cache_key: str, data: Dict[str, Any]) -> None:
        cache_file = CACHE_DIR / f"{cache_key}.json"
        try:
            with cache_file.open("w", encoding="utf-8") as handle:
                json.dump(data, handle, indent=2)
        except OSError:
            pass

    def _is_placeholder_api_key(self) -> bool:
        if not self.api_key:
            return True
        placeholder_values = {"replace_with_your_real_openweather_api_key", "your_api_key_here"}
        return self.api_key.strip().lower() in placeholder_values

    def _make_request(self, endpoint: str, params: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        params["appid"] = self.api_key
        try:
            response = requests.get(
                f"{self.base_url}/{endpoint}",
                params=params,
                timeout=10,
            )
            response.raise_for_status()
            return response.json()
        except requests.HTTPError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status == 401:
                print("Error: Invalid API key.")
            elif status == 404:
                print("Error: City not found.")
            elif status == 429:
                print("Error: API rate limit exceeded.")
            else:
                print(f"Error: API request failed with status {status}.")
        except requests.Timeout:
            print("Error: Request timed out.")
        except requests.ConnectionError:
            print("Error: Network connection error.")
        except Exception as exc:
            print(f"Error: {exc}")
        return None

    def _get_city_coordinates(self, city: str, country_code: Optional[str] = None) -> Optional[Dict[str, Any]]:
        query = f"{city},{country_code}" if country_code else city
        try:
            response = requests.get(
                "https://geocoding-api.open-meteo.com/v1/search",
                params={"name": query, "count": 1, "language": "en", "format": "json"},
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
        except Exception:
            return None

        results = data.get("results") or []
        if not results:
            return None

        result = results[0]
        return {
            "name": result.get("name", city),
            "country": result.get("country_code", ""),
            "latitude": result.get("latitude"),
            "longitude": result.get("longitude"),
        }

    def _weather_code_to_condition(self, weather_code: int) -> Tuple[str, str, str]:
        mapping = {
            0: ("Clear", "Clear sky", "☀️"),
            1: ("Mainly Clear", "Mainly clear", "🌤️"),
            2: ("Clouds", "Partly cloudy", "☁️"),
            3: ("Clouds", "Overcast", "☁️"),
            45: ("Mist", "Fog", "🌫️"),
            48: ("Mist", "Depositing rime fog", "🌫️"),
            51: ("Drizzle", "Light drizzle", "🌦️"),
            53: ("Drizzle", "Moderate drizzle", "🌦️"),
            55: ("Drizzle", "Dense drizzle", "🌦️"),
            61: ("Rain", "Slight rain", "🌧️"),
            63: ("Rain", "Moderate rain", "🌧️"),
            65: ("Rain", "Heavy rain", "🌧️"),
            71: ("Snow", "Slight snow fall", "❄️"),
            73: ("Snow", "Moderate snow fall", "❄️"),
            75: ("Snow", "Heavy snow fall", "❄️"),
            95: ("Thunderstorm", "Thunderstorm", "⛈️"),
            96: ("Thunderstorm", "Thunderstorm with hail", "⛈️"),
            99: ("Thunderstorm", "Thunderstorm with heavy hail", "⛈️"),
        }
        return mapping.get(weather_code, ("Clouds", "Cloudy", "☁️"))

    def _get_open_meteo_current_weather(self, city: str, country_code: Optional[str] = None) -> Optional[Dict[str, Any]]:
        location = self._get_city_coordinates(city, country_code)
        if not location:
            return None

        try:
            response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": location["latitude"],
                    "longitude": location["longitude"],
                    "current": "temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,pressure_msl,weather_code,is_day",
                    "timezone": "auto",
                },
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
        except Exception:
            return None

        current = data.get("current", {})
        condition, description, icon = self._weather_code_to_condition(current.get("weather_code", 0))
        return {
            "name": location.get("name", city),
            "sys": {"country": location.get("country", "")},
            "weather": [{"main": condition, "description": description}],
            "main": {
                "temp": current.get("temperature_2m"),
                "feels_like": current.get("apparent_temperature"),
                "humidity": current.get("relative_humidity_2m"),
                "pressure": current.get("pressure_msl"),
            },
            "wind": {"speed": current.get("wind_speed_10m")},
            "timezone": 0,
            "dt": int(time.time()),
            "icon": icon,
        }

    def _get_open_meteo_forecast(self, city: str, country_code: Optional[str] = None) -> Optional[Dict[str, Any]]:
        location = self._get_city_coordinates(city, country_code)
        if not location:
            return None

        try:
            response = requests.get(
                "https://api.open-meteo.com/v1/forecast",
                params={
                    "latitude": location["latitude"],
                    "longitude": location["longitude"],
                    "daily": "weather_code,temperature_2m_max,temperature_2m_min",
                    "forecast_days": 5,
                    "timezone": "auto",
                },
                timeout=10,
            )
            response.raise_for_status()
            data = response.json()
        except Exception:
            return None

        daily = data.get("daily", {})
        forecast_items = []
        for index, date_value in enumerate(daily.get("time", [])):
            condition, description, icon = self._weather_code_to_condition(daily.get("weather_code", [0])[index])
            forecast_items.append({
                "date": date_value,
                "high_c": daily.get("temperature_2m_max", [0])[index],
                "low_c": daily.get("temperature_2m_min", [0])[index],
                "high_f": (daily.get("temperature_2m_max", [0])[index] * 9 / 5) + 32 if daily.get("temperature_2m_max") else None,
                "low_f": (daily.get("temperature_2m_min", [0])[index] * 9 / 5) + 32 if daily.get("temperature_2m_min") else None,
                "condition": condition,
                "icon": icon,
                "description": description,
            })
        return {"city": {"timezone": 0}, "list": forecast_items}

    def get_current_weather(self, city: str, country_code: Optional[str] = None) -> Optional[Dict[str, Any]]:
        query = f"{city},{country_code}" if country_code else city
        cache_key = f"current_{query.lower().replace(' ', '_')}"
        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        if self._is_placeholder_api_key():
            data = self._get_open_meteo_current_weather(city, country_code)
        else:
            data = self._make_request("weather", {"q": query, "units": "metric"})

        if data:
            self._save_to_cache(cache_key, data)
        return data

    def get_forecast(self, city: str, country_code: Optional[str] = None) -> Optional[Dict[str, Any]]:
        query = f"{city},{country_code}" if country_code else city
        cache_key = f"forecast_{query.lower().replace(' ', '_')}"
        cached = self._get_cached_data(cache_key)
        if cached:
            return cached

        if self._is_placeholder_api_key():
            data = self._get_open_meteo_forecast(city, country_code)
        else:
            data = self._make_request("forecast", {"q": query, "units": "metric"})

        if data:
            self._save_to_cache(cache_key, data)
        return data
