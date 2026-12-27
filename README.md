# Al Ain Heat Safety Alert

Summer heat in Al Ain can feel far hotter than the air temperature.
This tool checks the next 48 hours and shows how hot it will feel each hour,
so teachers, coaches, outdoor workers and families can plan outdoor time safely.

## What it does
- Downloads the hourly forecast for Al Ain (temperature and humidity)
- Calculates the heat index ("feels like" temperature) for each hour
- Labels each hour: Safe, Caution, Extreme caution, Danger or Extreme danger
- Reports the hottest hour

![48-hour heat forecast for Al Ain](heat_chart.png)

## How to run it
1. Open [Google Colab](https://colab.research.google.com) and create a new notebook
2. Paste the code from `heat_alert.py` into a cell
3. Press Run

## Data sources
- Weather forecast: [Open-Meteo](https://open-meteo.com) (free, no API key)
- Heat index formula and risk levels: [US National Weather Service](https://www.wpc.ncep.noaa.gov/html/heatindex_equation.shtml)

## Next steps
- Show results in Arabic and English
- Compare Al Ain, Abu Dhabi and Dubai
