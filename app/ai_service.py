import requests

import os
from dotenv import load_dotenv

load_dotenv()

MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
MISTRAL_URL = "https://api.mistral.ai/v1/chat/completions"



def generate_summary(prompt: str) -> str:
    headers = {
        "Authorization": f"Bearer {MISTRAL_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "mistral-small",
        "messages": [
            {"role": "system", "content": "You are a professional LinkedIn analyst."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.4
    }

    try:
        res = requests.post(MISTRAL_URL, headers=headers, json=payload, timeout=60)
        if res.status_code != 200:
            return "AI summary unavailable."
        return res.json()["choices"][0]["message"]["content"]
    except Exception:
        return "AI summary unavailable."
