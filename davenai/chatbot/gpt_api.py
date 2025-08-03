import requests

class GptAPI:
    def __init__(self, api_key=None):
        self.api_url = "https://openrouter.ai/api/v1/chat/completions"
        self.api_key = api_key or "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"  # Remplace ou passe dynamiquement
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

    def query(self, prompt):
        data = {
            "model": "openai/gpt-3.5-turbo",
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }
        try:
            response = requests.post(self.api_url, json=data, headers=self.headers)
            response.raise_for_status()  # Gère les erreurs HTTP

            result = response.json()
            if "choices" in result and result["choices"]:
                return result["choices"][0]["message"]["content"].strip()
            elif "error" in result:
                return f"Erreur API : {result['error'].get('message', 'Inconnue')}"
            else:
                return "Erreur : réponse vide ou invalide."
        except requests.exceptions.RequestException as req_err:
            return f"Erreur de connexion : {req_err}"
        except Exception as e:
            return f"Erreur LLM : {e}"
