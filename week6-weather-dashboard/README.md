# 🌤️ Weather Dashboard Application

## Week 6 – Python Internship Project

### Project Description

The Weather Dashboard Application is a Python-based application that retrieves real-time weather information using an external weather API. It provides current weather conditions, a 5-day weather forecast, temperature conversion, weather details, and data export features through a user-friendly command-line interface.

This project demonstrates REST API integration, JSON processing, environment variable management, caching, and professional Python project organization.

---

# What I Learned

During this project, I learned the following concepts:

1. **API Integration**
   - Connecting Python applications with external REST APIs.
   - Using API keys securely.

2. **HTTP Requests**
   - Sending GET requests using the `requests` library.
   - Understanding request and response cycles.

3. **JSON Processing**
   - Reading and parsing JSON responses.
   - Extracting nested data from APIs.

4. **Error Handling**
   - Handling invalid city names.
   - Managing API failures.
   - Handling network connectivity issues.

5. **Environment Variables**
   - Storing API keys securely using `.env` files.
   - Using `python-dotenv` package.

6. **Package Management**
   - Installing external libraries using `pip`.
   - Managing project dependencies using `requirements.txt`.

---

# Features

- ✅ Search weather for any city worldwide
- ✅ Display current weather conditions
- ✅ Show 5-day weather forecast
- ✅ Temperature in Celsius or Fahrenheit
- ✅ Display humidity
- ✅ Display wind speed
- ✅ Display atmospheric pressure
- ✅ Weather condition descriptions
- ✅ Favorite cities support
- ✅ API response caching
- ✅ Weather data export to CSV
- ✅ Comprehensive error handling
- ✅ Interactive command-line interface

---

# Project Structure

```
week6-weather-dashboard/

│── weather_dashboard/
│   ├── __init__.py
│   ├── main.py
│   ├── weather_api.py
│   ├── weather_parser.py
│   ├── weather_display.py
│   ├── cache.py
│   ├── config.py
│   └── utils.py
│
├── data/
│   ├── cache.json
│   ├── favorites.json
│   └── exports/
│
├── tests/
│   ├── test_api.py
│   ├── test_parser.py
│   └── test_display.py
│
├── .env
├── requirements.txt
├── README.md
└── run.py
```

---

# How to Run

### Step 1

Clone the repository.

```bash
git clone <repository_url>
```

### Step 2

Navigate to the project folder.

```bash
cd week6-weather-dashboard
```

### Step 3

Create a virtual environment.

```bash
python -m venv .venv
```

### Step 4

Activate the virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

### Step 5

Install the required packages.

```bash
pip install -r requirements.txt
```

### Step 6

Create a `.env` file and add your API key.

```
API_KEY=your_openweathermap_api_key
```

### Step 7

Run the application.

```bash
python run.py
```

---

# Required Libraries

| Library | Purpose |
|----------|----------|
| requests | Send HTTP requests to weather API |
| python-dotenv | Load environment variables |
| colorama | Colored terminal output (Optional) |
| json | JSON processing |
| datetime | Date and time formatting |
| csv | Export weather reports |

---

# Sample Output

```
======================================================
            WEATHER DASHBOARD
======================================================

Current Weather

City        : Bengaluru
Temperature : 28°C
Feels Like  : 30°C
Humidity    : 68%
Wind Speed  : 12 km/h
Pressure    : 1008 hPa
Condition   : Clear Sky

------------------------------------------------------

5-Day Forecast

Monday      : 29°C
Tuesday     : 30°C
Wednesday   : 28°C
Thursday    : 27°C
Friday      : 29°C

------------------------------------------------------

Choose an Option

1. Search Weather
2. View Forecast
3. Favorite Cities
4. Export Weather Data
5. Exit

Enter Choice:
```

---

# Future Improvements

- Weather alerts
- Historical weather data
- Automatic location detection
- Weather comparison between cities
- Graphical User Interface (GUI)
- Weather charts and graphs

---

# Author

**Vaibhavi BH**

Python Internship

Week 6 – Weather Dashboard Application
