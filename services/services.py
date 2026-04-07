import requests
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent'

# Service pour appeler Gemini

def call_gemini(prompt):
    if not GEMINI_API_KEY:
        raise Exception("Clé API Gemini manquante.")
    headers = {"Content-Type": "application/json"}
    params = {"key": GEMINI_API_KEY}
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    try:
        response = requests.post(GEMINI_API_URL, headers=headers, params=params, json=data, timeout=10)
        response.raise_for_status()
        result = response.json()
        text = result['candidates'][0]['content']['parts'][0]['text']
        return text
    except Exception as e:
        return str(e)

# Exemple d'utilisation :
# prompt = "Analyse la compatibilité entre cette offre [...] et ce candidat [...]. Réponds au format JSON."
# result = call_gemini(prompt)
