from fetcher import get_city_data


class Location:
    """Base class representing a geographical location."""

    def __init__(self, name, latitude, longitude):
        self.name = name
        self.latitude = latitude
        self.longitude = longitude

    def __str__(self):
        return f"{self.name} ({self.latitude}, {self.longitude})"


class CityWeatherReport(Location):
    """Child class that fetches and structures weather & AQI data for a city."""

    def __init__(self, name, latitude, longitude, days=5):
        super().__init__(name, latitude, longitude)
        self.days = days
        self.weather_data = None
        self.aqi_data = None

    def fetch(self):
        """Fetch raw weather and AQI JSON using fetcher.py."""
        self.weather_data, self.aqi_data = get_city_data(
            self.latitude, self.longitude, self.days
        )
        return self.weather_data is not None and self.aqi_data is not None

    def classify_aqi(self, aqi):
        """Convert a numeric US AQI value into its standard category."""
        if aqi is None:
            return "Unknown"
        if aqi <= 50:
            return "Good"
        if aqi <= 100:
            return "Moderate"
        if aqi <= 150:
            return "Unhealthy for Sensitive Groups"
        if aqi <= 200:
            return "Unhealthy"
        if aqi <= 300:
            return "Very Unhealthy"
        return "Hazardous"

    def get_daily_records(self):
        """Combine daily weather with daily-averaged hourly AQI into clean dicts."""
        if not self.weather_data or not self.aqi_data:
            return []

        # Group hourly AQI and PM2.5 readings by date (YYYY-MM-DD)
        aqi_by_date = {}
        pm25_by_date = {}

        hourly = self.aqi_data["hourly"]
        for timestamp, aqi, pm25 in zip(
            hourly["time"], hourly["us_aqi"], hourly["pm2_5"]
        ):
            date = timestamp[:10]
            if date not in aqi_by_date:
                aqi_by_date[date] = []
                pm25_by_date[date] = []

            if aqi is not None:
                aqi_by_date[date].append(aqi)
            if pm25 is not None:
                pm25_by_date[date].append(pm25)

        daily = self.weather_data["daily"]
        records = []

        for i, date in enumerate(daily["time"]):
            day_aqi = aqi_by_date.get(date, [])
            day_pm25 = pm25_by_date.get(date, [])

            avg_aqi = round(sum(day_aqi) / len(day_aqi), 1) if day_aqi else None
            avg_pm25 = round(sum(day_pm25) / len(day_pm25), 1) if day_pm25 else None

            records.append(
                {
                    "city": self.name,
                    "date": date,
                    "temp_max": daily["temperature_2m_max"][i],
                    "temp_min": daily["temperature_2m_min"][i],
                    "precipitation_mm": daily["precipitation_sum"][i],
                    "avg_aqi": avg_aqi,
                    "avg_pm2_5": avg_pm25,
                }
            )

        return records

    def get_summary(self):
        """Return a 5-day overview dictionary for this city."""
        records = self.get_daily_records()
        if not records:
            return None

        valid_aqi = [r["avg_aqi"] for r in records if r["avg_aqi"] is not None]
        avg_aqi = round(sum(valid_aqi) / len(valid_aqi), 1) if valid_aqi else None
        peak_aqi = max(valid_aqi) if valid_aqi else None

        return {
            "city": self.name,
            "avg_max_temp": round(
                sum(r["temp_max"] for r in records) / len(records), 1
            ),
            "avg_min_temp": round(
                sum(r["temp_min"] for r in records) / len(records), 1
            ),
            "total_rain_mm": round(sum(r["precipitation_mm"] for r in records), 1),
            "avg_aqi": avg_aqi,
            "peak_aqi": peak_aqi,
            "aqi_category": self.classify_aqi(avg_aqi),
        }


if __name__ == "__main__":
    delhi = CityWeatherReport("Delhi", 28.6139, 77.2090)
    print("Testing:", delhi)

    if delhi.fetch():
        print("\nSummary:", delhi.get_summary())
        print("\nFirst day record:", delhi.get_daily_records()[0])