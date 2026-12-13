import io
import os
import base64
import requests
from typing import Optional
from gtts import gTTS

def synthesize_odia_audio(text: str) -> tuple[Optional[str], str]:
    sarvam_key = os.getenv("SARVAM_API_KEY", "").strip()
    if sarvam_key:
        try:
            r = requests.post(
                "https://api.sarvam.ai/text-to-speech",
                headers={"api-subscription-key": sarvam_key, "Content-Type": "application/json"},
                json={
                    "inputs": [text[:450]],
                    "target_language_code": "od-IN",
                    "speaker": "priya",
                    "model": "bulbul:v3",
                },
                timeout=6,
            )
            if r.status_code == 200 and r.json().get("audios"):
                return r.json()["audios"][0], "Sarvam AI Bulbul (od-IN)"
        except Exception:
            pass


    try:
        tts = gTTS(text=text[:450], lang="or", slow=False)
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        return base64.b64encode(buf.read()).decode("utf-8"), "gTTS Odia (Free Fallback)"
    except Exception:
        return None, "Audio Offline"