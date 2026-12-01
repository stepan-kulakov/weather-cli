from typing import Optional

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT_SECONDS = 10

WEATHER_DESCRIPTIONS = {
    0: "Clear sky",
    1: "Mostly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Freezing fog",
    51: "Light drizzle",
    53: "Drizzle",
    55: "Heavy drizzle",
    56: "Freezing drizzle",
    57: "Heavy freezing drizzle",
    61: "Light rain",
    63: "Rain",
    65: "Heavy rain",
    66: "Freezing rain",
    67: "Heavy freezing rain",
    71: "Light snow",
    73: "Snow",
    75: "Heavy snow",
    77: "Snow grains",
    80: "Light rain showers",
    81: "Rain showers",
    82: "Heavy rain showers",
    85: "Light snow showers",
    86: "Heavy snow showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with heavy hail",
}


def describe_weather(code: int) -> str:
    return WEATHER_DESCRIPTIONS.get(code, "Unknown")


def find_city(name: str) -> Optional[dict]:
    response = requests.get(
        GEOCODING_URL,
        params={"name": name, "count": 1},
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    results = response.json().get("results")
    if not results:
        return None
    return results[0]


def get_current_weather(latitude: float, longitude: float) -> dict:
    response = requests.get(
        FORECAST_URL,
        params={
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,wind_speed_10m,weather_code,relative_humidity_2m",
        },
        timeout=TIMEOUT_SECONDS,
    )
    response.raise_for_status()
    return response.json()["current"]


def main() -> None:
    city_name = input("City: ").strip()
    if not city_name:
        print("Please enter a city name.")
        return

    try:
        city = find_city(city_name)
        if city is None:
            print(f"City '{city_name}' was not found.")
            return
        current = get_current_weather(city["latitude"], city["longitude"])
    except requests.exceptions.RequestException as error:
        print(f"Could not get the weather: {error}")
        return

    place = f"{city['name']}, {city.get('country', 'unknown country')}"
    print(f"Weather in {place}")
    print(f"Conditions: {describe_weather(current['weather_code'])}")
    print(f"Temperature: {current['temperature_2m']} °C")
    print(f"Wind: {current['wind_speed_10m']} km/h")
    print(f"Humidity: {current['relative_humidity_2m']} %")

if __name__ == "__main__":
    main()