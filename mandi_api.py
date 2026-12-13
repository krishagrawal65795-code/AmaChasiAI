import os
import requests

def fetch_mandi_prices(district: str, cached_paddy: int, cached_moong: int, market_name: str) -> dict:
    api_key = os.getenv("OGD_API_KEY", "").strip()
    if api_key:
        try:
            url = (
                "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"
                f"?api-key={api_key}&format=json&filters[state]=Odisha&filters[district]={district}&limit=5"
            )
            r = requests.get(url, timeout=4)
            if r.status_code == 200 and r.json().get("records"):
                rec = r.json()["records"][0]
                return {
                    "source": "OGD Agmarknet Live API",
                    "market": rec.get("market", market_name),
                    "paddy_rate": f"₹{rec.get('modal_price', cached_paddy)} / Quintal",
                    "moong_rate": f"₹{cached_moong:,} / Quintal",
                }
        except Exception:
            pass

    return {
        "source": "SQLite Agmarknet Cache (Odisha RMC)",
        "market": market_name,
        "paddy_rate": f"₹{cached_paddy:,} / Quintal",
        "moong_rate": f"₹{cached_moong:,} / Quintal",
    }