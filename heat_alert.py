"""
Al Ain Heat Safety Alert
Finds the safest hours for outdoor activity in the next 48 hours,
using the heat index (how hot it actually feels to the body).

Data: Open-Meteo forecast API (free, no API key)
Formula: US National Weather Service heat index (Rothfusz regression)
"""

import math
import requests

# ---------- Step 1: settings ----------
CITY = "Al Ain"
LATITUDE = 24.19
LONGITUDE = 55.76
HOURS_TO_CHECK = 48


# ---------- Step 2: get the forecast ----------
def get_forecast(lat, lon):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m,relative_humidity_2m",
        "timezone": "Asia/Dubai",
        "forecast_days": 3,
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()          # stop with an error if the request failed
    data = response.json()               # turn the reply into a Python dictionary
    hourly = data["hourly"]
    return hourly["time"], hourly["temperature_2m"], hourly["relative_humidity_2m"]


# ---------- Step 3: heat index ----------
def c_to_f(c):
    return c * 9 / 5 + 32


def f_to_c(f):
    return (f - 32) * 5 / 9


def heat_index_c(temp_c, humidity):
    """Heat index in °C from air temperature (°C) and relative humidity (%)."""
    T = c_to_f(temp_c)
    RH = humidity

    # Simple formula first (used when it is not very hot)
    hi = 0.5 * (T + 61.0 + (T - 68.0) * 1.2 + RH * 0.094)

    # Full NWS regression when the result is 80 °F or more
    if (hi + T) / 2 >= 80:
        hi = (-42.379 + 2.04901523 * T + 10.14333127 * RH
              - 0.22475541 * T * RH - 0.00683783 * T * T
              - 0.05481717 * RH * RH + 0.00122874 * T * T * RH
              + 0.00085282 * T * RH * RH - 0.00000199 * T * T * RH * RH)

        # Adjustment for very dry air
        if RH < 13 and 80 <= T <= 112:
            hi -= ((13 - RH) / 4) * math.sqrt((17 - abs(T - 95)) / 17)
        # Adjustment for very humid air
        elif RH > 85 and 80 <= T <= 87:
            hi += ((RH - 85) / 10) * ((87 - T) / 5)

    return f_to_c(hi)


# ---------- Step 4: risk level (NWS categories, converted to °C) ----------
def risk_level(hi_c):
    hi_f = c_to_f(hi_c)
    if hi_f < 80:
        return "Safe"
    elif hi_f < 90:
        return "Caution"
    elif hi_f < 103:
        return "Extreme caution"
    elif hi_f < 125:
        return "Danger"
    else:
        return "Extreme danger"


# ---------- Step 5: report ----------
def main():
    times, temps, hums = get_forecast(LATITUDE, LONGITUDE)

    rows = []
    for time, temp, hum in zip(times[:HOURS_TO_CHECK], temps, hums):
        hi = heat_index_c(temp, hum)
        rows.append((time, temp, hum, hi, risk_level(hi)))

    print(f"Heat forecast for {CITY}, next {HOURS_TO_CHECK} hours\n")
    for time, temp, hum, hi, level in rows:
        print(f"{time}  air {temp:5.1f}°C  humidity {hum:3.0f}%  feels {hi:5.1f}°C  {level}")

    safe_hours = [r[0] for r in rows if r[4] in ("Safe", "Caution")]
    worst = max(rows, key=lambda r: r[3])
    print(f"\nHours that are Safe or Caution: {len(safe_hours)} of {len(rows)}")
    print(f"Hottest hour: {worst[0]} (feels like {worst[3]:.1f}°C, {worst[4]})")


if __name__ == "__main__":
    main()
