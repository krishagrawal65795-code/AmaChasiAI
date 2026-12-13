import os
import json
from typing import Optional
from dotenv import load_dotenv
from adaption import Adaption

load_dotenv()
client = Adaption()

SYSTEM_INSTRUCTIONS = (
    "You are KrishiAdapt Odisha, an expert agricultural advisor grounded in OUAT package of practices. "
    "Always factor in the farmer's block soil pH, nutrient deficits, and live wind/rain spray window. "
    "Return ONLY valid JSON with exact keys: "
    "odia_advice (2-3 clear sentences in Odia with exact per-acre safe dosage), "
    "english_advice (short English summary factoring in soil pH and spray window), "
    "diagnosis (crop disease or issue name), "
    "remedy (chemical or cultural action), "
    "dosage_per_acre (exact per-acre dose), "
    "safety_guardrail (warning against Urea during Leaf Blast or banned Streptocycline)."
)

def run_adaption_inference(
    block: dict,
    weather: dict,
    mandi: dict,
    vision: Optional[dict],
    farmer_query: str,
    previous_response_id: Optional[str] = None,
) -> tuple[dict, str, Optional[str]]:
    model_id = os.getenv("ADAPTION_MODEL", "qwen3.5-397b")
    dataset_id = os.getenv("ADAPTION_DATASET_ID", "").strip()

    prompt_input = (
        f"District: {block['district']} ({block['block']})\n"
        f"Soil Health Card: {block['soil_type']}, pH {block['ph']}, Deficiencies: {block['deficiencies']}\n"
        f"Live Weather: {weather['temp_c']}°C, Wind {weather['wind_kmh']} km/h, Spray Window: {weather['spray_window']}\n"
        f"Leaf Vision Triage: {vision['predicted_disease'] if vision else 'None'}\n"
        f"Mandi Intel: {mandi['market']} | Paddy {mandi['paddy_rate']} | Moong {mandi['moong_rate']}\n"
        f"Farmer Query: {farmer_query}"
    )

    kwargs = {
        "model": model_id,
        "instructions": SYSTEM_INSTRUCTIONS,
        "input": prompt_input,
        "temperature": 0.2,
        "store": True,
    }
    if previous_response_id:
        kwargs["previous_response_id"] = previous_response_id
    if dataset_id:
        kwargs["tools"] = [{"type": "file_search", "dataset_ids": [dataset_id]}]
    if model_id.startswith("stack:"):
        kwargs["agentic_memory"] = True

    try:
        res = client.responses.create(**kwargs)
        raw = res.output_text.strip()
        if "```" in raw:
            raw = raw.split("```")[1].replace("json", "", 1).strip()
        ai_data = json.loads(raw)
        return ai_data, f"Adaption Labs Live ({model_id})", res.id
    except Exception as e:
        fallback = {
            "odia_advice": "ବାତ୍ୟା ଓ ଲୁଣିଆ ପାଣି ପରେ ଧାନରେ ମାଟିଆ ଦାଗ (Brown Spot) ରୋଗ ଦେଖାଯାଏ। ଏକର ପ୍ରତି ୪୦୦ ଗ୍ରାମ Mancozeb 75% WP କୁ ୨୦୦ ଲିଟର ପାଣିରେ ମିଶାଇ ସ୍ପ୍ରେ କରନ୍ତୁ ଏବଂ ୧୦ କେଜି ପଟାସ (MOP) ଦିଅନ୍ତୁ।",
            "english_advice": f"OUAT Safe Fallback ({str(e)[:60]}): Spray Mancozeb 75% WP @ 400g/acre and address {block['deficiencies']}.",
            "diagnosis": vision["predicted_disease"] if vision else "Brown Spot (Bipolaris oryzae)",
            "remedy": "Mancozeb 75% WP + Potash (MOP)",
            "dosage_per_acre": "400g in 200L water / acre",
            "safety_guardrail": "Do not apply Urea during active leaf infection; never use banned Streptocycline.",
        }
        return fallback, "OUAT Safe Fallback (Check ADAPTION_API_KEY)", None