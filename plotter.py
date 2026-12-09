from pathlib import Path
import matplotlib.pyplot as plt

OUTPUT_DIR = Path("output")


def plot_city_comparison(daily_df):
    """Generate and save a multi-city temperature and AQI trend chart."""
    if daily_df.empty:
        print("No data available to plot.")
        return None

    OUTPUT_DIR.mkdir(exist_ok=True)
    chart_path = OUTPUT_DIR / "weather_aqi_comparison.png"

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), sharex=True)

    # Panel 1: Daily Max Temperature (°C)
    for city, group in daily_df.groupby("city"):
        ax1.plot(
            group["date"],
            group["temp_max"],
            marker="o",
            linewidth=2,
            label=city,
        )

    ax1.set_title("5-Day Max Temperature Comparison (°C)", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Max Temp (°C)")
    ax1.grid(True, linestyle="--", alpha=0.5)
    ax1.legend(loc="best")

    # Panel 2: Daily Average US AQI
    for city, group in daily_df.groupby("city"):
        ax2.plot(
            group["date"],
            group["avg_aqi"],
            marker="s",
            linewidth=2,
            label=city,
        )

    ax2.axhline(50, color="green", linestyle=":", linewidth=1.2, label="Good (50)")
    ax2.axhline(100, color="orange", linestyle=":", linewidth=1.2, label="Moderate (100)")
    ax2.set_title("5-Day Average Air Quality (US AQI)", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("US AQI")
    ax2.grid(True, linestyle="--", alpha=0.5)
    ax2.legend(loc="best")

    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close(fig)

    return chart_path