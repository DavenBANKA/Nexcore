
import requests
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render
import json
import logging
from django.conf import settings

# Configure logging
logger = logging.getLogger(__name__)


def home(request):
    return render(request, 'accueil.html')


@csrf_exempt
def chat(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            prompt = data.get('prompt')
            if not prompt:
                logger.warning("POST request to chat view with missing prompt")
                return JsonResponse({'error': 'Aucun prompt fourni'}, status=400)

            API_URL = "https://openrouter.ai/api/v1/chat/completions"
            HEADERS = {
                "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "openai/gpt-3.5-turbo",
                "messages": [{"role": "user", "content": prompt}]
            }

            logger.debug("Sending request to OpenRouter API: %s with payload: %s", API_URL, payload)
            response = requests.post(API_URL, json=payload, headers=HEADERS, timeout=10)
            logger.debug("API response: %s (status: %s)", response.text, response.status_code)
            response.raise_for_status()

            try:
                result = response.json()
            except ValueError:
                logger.error("⚠️ La réponse n'est pas un JSON valide : %s", response.text)
                return JsonResponse({'error': 'Réponse de l’API invalide (non JSON)'}, status=500)

            # Vérification détaillée de la structure JSON
            if not isinstance(result, dict):
                logger.error("Invalid API response: Response is not a dictionary: %s", result)
                return JsonResponse({'error': 'Réponse API invalide : format non attendu'}, status=500)
            if 'choices' not in result or not result['choices']:
                logger.error("Invalid API response: Missing or empty 'choices': %s", result)
                return JsonResponse({'error': 'Réponse API invalide : aucune choix trouvé'}, status=500)
            if 'message' not in result['choices'][0] or 'content' not in result['choices'][0]['message']:
                logger.error("Invalid API response: Missing 'message' or 'content': %s", result)
                return JsonResponse({'error': 'Réponse API invalide : contenu manquant'}, status=500)

            content = result['choices'][0]['message']['content'].strip()
            return JsonResponse({'response': content})

        except requests.exceptions.HTTPError as http_err:
            if response.status_code == 503:
                logger.error("OpenRouter API unavailable: %s", str(http_err))
                return JsonResponse(
                    {'error': 'Le service OpenRouter est temporairement indisponible. Veuillez réessayer plus tard.'},
                    status=503)
            elif response.status_code == 401:
                logger.error("Unauthorized access to OpenRouter API: %s", str(http_err))
                return JsonResponse({'error': 'Clé API invalide. Veuillez vérifier votre configuration.'}, status=401)
            elif response.status_code == 429:
                logger.error("Rate limit exceeded for OpenRouter API: %s", str(http_err))
                return JsonResponse({'error': 'Limite de requêtes dépassée. Veuillez vérifier votre quota OpenRouter.'},
                                    status=429)
            logger.error("HTTP error from OpenRouter API: %s", str(http_err))
            return JsonResponse({'error': f"Erreur HTTP : {str(http_err)}"}, status=500)
        except requests.exceptions.Timeout:
            logger.error("Timeout when connecting to OpenRouter API")
            return JsonResponse({'error': 'Délai d\'attente dépassé pour l\'API OpenRouter. Veuillez réessayer.'},
                                status=504)
        except requests.exceptions.ConnectionError as conn_err:
            logger.error("Connection error to OpenRouter API: %s", str(conn_err))
            return JsonResponse({'error': 'Erreur de connexion à l’API OpenRouter. Vérifiez votre connexion réseau.'},
                                status=503)
        except requests.exceptions.RequestException as req_err:
            logger.error("Request error to OpenRouter API: %s", str(req_err))
            return JsonResponse({'error': f"Erreur réseau/API : {str(req_err)}"}, status=500)
        except json.JSONDecodeError as json_err:
            logger.error("Invalid JSON in chat view request: %s", str(json_err))
            return JsonResponse({'error': 'Requête JSON invalide'}, status=400)
        except AttributeError as attr_err:
            logger.error("Attribute error in chat view: %s", str(attr_err))
            return JsonResponse({'error': 'Erreur interne : structure de réponse API invalide'}, status=500)
        except Exception as e:
            logger.error("Unexpected error in chat view: %s", str(e))
            return JsonResponse({'error': f"Erreur serveur : {str(e)}"}, status=500)

    else:
        logger.warning("Unsupported method %s in chat view", request.method)
        return JsonResponse({'error': 'Méthode non autorisée'}, status=405)


def privacy(request):
    return render(request, 'privacy.html')


def terms(request):
    return render(request, 'terms.html')


def cookies(request):
    return render(request, 'cookies.html')


def gdpr(request):
    return render(request, 'gdpr.html')


def faq(request):
    return render(request, 'faq.html')


def webinars(request):
    return render(request, 'webinars.html')


def help_center(request):
    return render(request, 'help_center.html')


def blog(request):
    return render(request, 'blog.html')


def documentation(request):
    return render(request, 'documentation.html')


