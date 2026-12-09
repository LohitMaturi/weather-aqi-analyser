from pathlib import Path
import pandas as pd

from models import CityWeatherReport

DATA_DIR = Path("data")
OUTPUT_DIR = Path("output")


def build_dataframes(reports):
    """Turn fetched CityWeatherReport objects into daily and summary DataFrames."""
    all_daily = []
    all_summaries = []

    for report in reports:
        all_daily.extend(report.get_daily_records())
        summary = report.get_summary()
        if summary:
            all_summaries.append(summary)

    daily_df = pd.DataFrame(all_daily)
    summary_df = pd.DataFrame(all_summaries)

    if not summary_df.empty:
        summary_df = summary_df.sort_values(
            by="avg_aqi", ascending=True, na_position="last"
        ).reset_index(drop=True)
        summary_df.insert(0, "cleanest_rank", range(1, len(summary_df) + 1))

    return daily_df, summary_df


def save_reports(daily_df, summary_df):
    """Export daily records to data/ (CSV) and a multi-sheet report to output/ (Excel)."""
    DATA_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    csv_path = DATA_DIR / "weather_aqi_daily.csv"
    excel_path = OUTPUT_DIR / "weather_aqi_report.xlsx"

    daily_df.to_csv(csv_path, index=False)

    with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
        summary_df.to_excel(writer, sheet_name="City Summary", index=False)
        daily_df.to_excel(writer, sheet_name="Daily Data", index=False)

    return csv_path, excel_path


if __name__ == "__main__":
    sample_cities = [
        ("Delhi", 28.6139, 77.2090),
        ("Mumbai", 19.0760, 72.8777),
        ("Bengaluru", 12.9716, 77.5946),
    ]

    reports = []
    for name, lat, lon in sample_cities:
        city = CityWeatherReport(name, lat, lon)
        if city.fetch():
            reports.append(city)

    daily_df, summary_df = build_dataframes(reports)
    csv_file, excel_file = save_reports(daily_df, summary_df)

    print("\n--- 5-Day City Summary (Cleanest to Most Polluted) ---")
    print(summary_df.to_string(index=False))
    print(f"\nSaved CSV to:   {csv_file}")
    print(f"Saved Excel to: {excel_file}")