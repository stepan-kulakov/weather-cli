# weather-cli

A command-line weather app written in Python. You enter a city name and the program shows the current weather. Data comes from the free [Open-Meteo](https://open-meteo.com/) API, so no API key is needed.

## Features

- Finds a city by name (geocoding API)
- Shows current conditions, temperature and wind speed
- Handles unknown cities, empty input and network errors

## Requirements

- Python 3.10 or newer
- The `requests` library

## How to run (Windows, PowerShell)

```
git clone https://github.com/stepan-kulakov/weather-cli.git
cd weather-cli
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python weather.py
```

## Example

```
City: London
Weather in London, United Kingdom
Conditions: Light drizzle
Temperature: 10.6 °C
Wind: 18.4 km/h
Humidity: 92 %

```

## How it works

1. The city name is sent to the Open-Meteo geocoding API, which returns coordinates.
2. The coordinates are sent to the forecast API, which returns the current weather.
3. The program prints the result in a readable form.

## Project structure

| File | Purpose |
|---|---|
| `weather.py` | The whole program: API calls, error handling, output |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Keeps `.venv/` and `__pycache__/` out of Git |

## What I learned

- Calling a web API with `requests` and reading JSON
- Handling network errors with `try/except`
- Type hints and small, single-purpose functions
- Working with Git and GitHub