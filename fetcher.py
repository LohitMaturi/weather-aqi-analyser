import requests

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
AQI_URL = "https://air-quality-api.open-meteo.com/v1/air-quality"


def fetch_json(url, params):
    """Send a GET request and return parsed JSON, or None if it fails."""
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as err:
        print(f"API request failed: {err}")
        return None


def get_city_data(latitude, longitude, days=5):
    """Fetch 5-day daily weather and hourly AQI data for one coordinate."""
    weather_params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "forecast_days": days,
        "timezone": "Asia/Kolkata",
    }

    aqi_params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "pm2_5,us_aqi",
        "forecast_days": days,
        "timezone": "Asia/Kolkata",
    }

    weather_data = fetch_json(WEATHER_URL, weather_params)
    aqi_data = fetch_json(AQI_URL, aqi_params)
    return weather_data, aqi_data


if __name__ == "__main__":
    # Quick test using Delhi's coordinates
    weather, aqi = get_city_data(28.6139, 77.2090)

    if weather and aqi:
        print("Weather dates:", weather["daily"]["time"])
        print("Max temps (°C):", weather["daily"]["temperature_2m_max"])
        print("First 5 hourly US AQI values:", aqi["hourly"]["us_aqi"][:5])