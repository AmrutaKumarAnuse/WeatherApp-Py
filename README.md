# WeatherApp-Py
A simple Weather Forecast App using the OpenWeatherMap API. This project includes a Tkinter GUI and a CLI fallback.

## Features
- Fetches current weather for a city using OpenWeatherMap.
- Simple Tkinter GUI with API key input and result display.
- CLI fallback for environments without GUI support.

## Setup
1. Get a free API key from OpenWeatherMap: https://openweathermap.org/api
2. (Option A) Set environment variable (recommended):
   - Linux/macOS: `export OPENWEATHER_API_KEY=your_api_key`
   - Windows (PowerShell): `$env:OPENWEATHER_API_KEY = 'your_api_key'`
3. (Option B) Or paste key into the GUI's API Key field and click Save (session only).
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Run
- GUI (default): `python weather_app.py`
- CLI: `python weather_app.py` and follow prompts if GUI fails.

## Notes
- The app uses OpenWeatherMap's current weather API (free tier). Responses are in Kelvin; the app converts to Celsius.
- Handle your API key securely; do not commit it to public repos.
