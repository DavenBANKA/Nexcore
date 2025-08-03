import requests
import os

# 🔐 Clé API OpenRouter (remplace par ta clé personnelle OU utilise un .env sécurisé)
API_KEY = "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"

# URL de l'API OpenRouter
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# En-têtes requis pour l'appel à l'API
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# Fonction principale pour interroger GPT via OpenRouter
def query_gpt(prompt):
    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    try:
        response = requests.post(API_URL, json=data, headers=HEADERS)
        response.raise_for_status()  # Lève une erreur HTTP si code != 200

        result = response.json()

        # Vérifie que la réponse contient des choix
        if 'choices' in result and len(result['choices']) > 0:
            return result['choices'][0]['message']['content'].strip()
        elif 'error' in result:
            return f"Erreur API : {result['error'].get('message', 'Message inconnu')}"
        else:
            return "Erreur : réponse invalide de l'API."

    except requests.exceptions.RequestException as req_err:
        return f"Erreur réseau/API : {req_err}"

    except Exception as e:
        return f"Erreur LLM : {str(e)}"
