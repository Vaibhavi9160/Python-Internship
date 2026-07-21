# Week 6 - Weather Dashboard Application

A command-line weather dashboard that can fetch live weather data for a city using Open-Meteo, with optional support for an OpenWeatherMap API key.

## Features

- Current weather lookup by city
- 5-day weather forecast
- Celsius/Fahrenheit unit toggle
- Favorite city saving and viewing
- Weather data export to CSV
- Built-in fallback to live data from Open-Meteo when no OpenWeather key is configured

## Setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Optional: create a `.env` file in the project root with an OpenWeather API key if you want to use OpenWeather instead of the default live Open-Meteo source:

```env
OPENWEATHER_API_KEY=your_api_key_here
```

4. Run the dashboard:

```bash
python weather_dashboard/main.py
```

## Usage

- Choose option 1 to search for a city.
- Enter a city name to view the current weather and 5-day forecast.
- Use option 3 to switch between Celsius and Fahrenheit.
- Use option 4 to export the current weather results to CSV.
