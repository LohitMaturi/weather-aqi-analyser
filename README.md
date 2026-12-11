# Multi-City Weather & AQI Analyser

A modular Python CLI tool that fetches 5-day weather forecasts and hourly air quality data for major Indian cities from the Open-Meteo API, structures the records using Object-Oriented Programming, exports multi-sheet Excel and CSV reports, and generates a comparison chart.

## Features
- **Live API Integration (`fetcher.py`):** Pulls 5-day temperature, rainfall, PM2.5, and US AQI data from Open-Meteo without requiring an API key.
- **OOP Architecture (`models.py`):** Models geographical coordinates with a base `Location` class and inherits city-level aggregation and AQI classification in `CityWeatherReport`.
- **Data Analysis & Export (`analyser.py`):** Ranks cities from cleanest to most polluted using `pandas` and exports `data/weather_aqi_daily.csv` plus a two-tab workbook at `output/weather_aqi_report.xlsx`.
- **Visualisation (`plotter.py`):** Plots a two-panel `matplotlib` trend comparison of daily max temperatures and average US AQI against standard health thresholds.

## Sample Output
![5-Day Weather and AQI Comparison](output/weather_aqi_comparison.png)

## Setup & Run
1. Clone the repository and open the folder:
   ```bash
   git clone [https://github.com/](https://github.com/)<LohitMaturi/weather-aqi-analyser.git
   cd weather-aqi-analyser
   ```
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies and run the pipeline:
   ```powershell
   pip install -r requirements.txt
   python main.py
   ```