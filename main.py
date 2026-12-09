from models import CityWeatherReport
from analyser import build_dataframes, save_reports
from plotter import plot_city_comparison

CITIES = [
    ("Delhi", 28.6139, 77.2090),
    ("Mumbai", 19.0760, 72.8777),
    ("Bengaluru", 12.9716, 77.5946),
    ("Kolkata", 22.5726, 88.3639),
    ("Chennai", 13.0827, 80.2707),
]


def main():
    print("Fetching 5-day weather and AQI forecasts...\n")
    reports = []

    for name, lat, lon in CITIES:
        city = CityWeatherReport(name, lat, lon)
        if city.fetch():
            print(f"  [OK] {city}")
            reports.append(city)
        else:
            print(f"  [FAILED] {city}")

    if not reports:
        print("Could not fetch data for any city. Check your internet connection.")
        return

    daily_df, summary_df = build_dataframes(reports)
    csv_path, excel_path = save_reports(daily_df, summary_df)
    chart_path = plot_city_comparison(daily_df)

    print("\n=== 5-Day City Comparison (Cleanest to Most Polluted) ===")
    print(summary_df.to_string(index=False))

    print("\nGenerated files:")
    print(f"  - Daily CSV:    {csv_path}")
    print(f"  - Excel Report: {excel_path}")
    if chart_path:
        print(f"  - AQI Chart:    {chart_path}")


if __name__ == "__main__":
    main()