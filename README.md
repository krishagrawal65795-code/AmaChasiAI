# 🌾 KrishiAdapt Odisha Pro
**Hyper-Local Odia Voice, Leaf Vision & FPO Market Intelligence — Powered by Adaption Labs**  
*Built for HackOdisha 6.0*

## 🚨 Problem Statement
Smallholder farmers in Odisha face three compounding challenges:
1. **Hyper-local soil & climate extremes:** Coastal salinity (Kendrapara), deltaic waterlogging (Puri), and acidic red laterite soils (Koraput) require block-specific agronomy—not generic national advice.
2. **Unsafe generic AI advice:** Standard LLMs hallucinate per-acre dosages, ignore live wind/rain spray windows, and often recommend Urea during active fungal outbreaks (worsening Leaf Blast/BLB).
3. **Language & market barriers:** Farmers need spoken Odia guidance and direct FPO aggregation to capture fair mandi prices.

## 💡 Solution Architecture
**KrishiAdapt Odisha Pro** combines **Adaption Labs** with live agricultural APIs in a modular FastAPI + PWA stack:

* **Adaption Labs (`adaption` SDK):** Uses **Adaptive Data** on OUAT crop guidelines + Odisha block soil health cards, and runs live inference (`qwen3.5-397b`) with structured JSON guardrails and multi-turn conversation memory (`store=True`).
* **Open-Meteo Agromet API (Live):** Fetches real-time district temperature, humidity, wind speed, and precipitation to compute live `SAFE / UNSAFE FOR SPRAYING` windows.
* **Sarvam AI Bulbul (`od-IN`) + gTTS Fallback:** Converts Odia agronomy advice into natural spoken Odia audio.
* **Leaf Vision Pathology Triage:** Local pixel-level lesion analyzer that detects brown necrosis and yellow chlorosis from uploaded leaf photos and injects the diagnosis into Adaption's prompt.
* **OGD Agmarknet + SQLite FPO Ledger:** Tracks Odisha RMC mandi modal prices and lets farmers log harvest lots for FPO truck aggregation.

## 🛠️ Tech Stack
* **Backend:** Python, FastAPI, Uvicorn, SQLite, Pillow, NumPy
* **AI & Voice:** Adaption Labs SDK, Sarvam AI Bulbul (`od-IN`), Browser Web Speech API, gTTS
* **Data & Telemetry:** Open-Meteo API, OGD India Agmarknet API
* **Frontend:** Lightweight, low-bandwidth Progressive Web App (`HTML/CSS/JS`)

## 🚀 Quick Start
```bash
git clone <your-repo-url>
cd krishi-adapt-pro
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt