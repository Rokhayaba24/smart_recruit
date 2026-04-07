import os
import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent'

def analyze_match(offer_description, candidate_bio):
    if not GEMINI_API_KEY:
        raise Exception("Clé API Gemini manquante.")
    prompt = (
        f"Analyse la compatibilité entre cette offre [{offer_description}] et ce candidat [{candidate_bio}]. "
        "Réponds exclusivement au format JSON avec les clés 'score' (0-100) et 'justification' (max 200 caractères)."
    )
    headers = {"Content-Type": "application/json"}
    params = {"key": GEMINI_API_KEY}
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    try:
        response = requests.post(GEMINI_API_URL, headers=headers, params=params, json=data, timeout=30)
        response.raise_for_status()
        result = response.json()
        text = result['candidates'][0]['content']['parts'][0]['text']
        import json as pyjson
        return pyjson.loads(text)
    except requests.Timeout:
        return {"error": "Le service Gemini a dépassé le temps limite (timeout)"}
    except requests.RequestException as e:
        return {"error": f"Erreur de requête Gemini : {str(e)}"}
    except Exception as e:
        return {"error": f"Erreur inattendue Gemini : {str(e)}"}
