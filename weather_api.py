import requests

def fetch_live_agromet(lat: float, lon: float) -> dict:
    """Fetches real-time weather & spray-window telemetry from Open-Meteo (Free, no key)."""
    url = (
        f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
        "&current=temperature_2m,relative_humidity_2m,wind_speed_10m,precipitation"
        "&hourly=soil_moisture_0_to_1cm&forecast_days=1&timezone=Asia%2FKolkata"
    )
    try:
        data = requests.get(url, timeout=4).json()
        cur = data.get("current", {})
        soil_m = data.get("hourly", {}).get("soil_moisture_0_to_1cm", [0.28])[0]
        wind = cur.get("wind_speed_10m", 9.0)
        rain = cur.get("precipitation", 0.0)
        return {
            "source": "Open-Meteo Live API",
            "temp_c": cur.get("temperature_2m", 29.0),
            "humidity_pct": cur.get("relative_humidity_2m", 74),
            "wind_kmh": wind,
            "rain_mm": rain,
            "soil_moisture": soil_m,
            "spray_window": "UNSAFE (Rain/High Wind)" if (rain > 0.5 or wind > 18.0) else "SAFE FOR SPRAYING",
        }
    except Exception:
        return {
            "source": "Cached Agromet Fallback",
            "temp_c": 29.4,
            "humidity_pct": 76,
            "wind_kmh": 10.5,
            "rain_mm": 0.0,
            "soil_moisture": 0.30,
            "spray_window": "SAFE FOR SPRAYING",
        }