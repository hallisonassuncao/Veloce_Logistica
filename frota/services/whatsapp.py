import logging
import requests
from django.conf import settings

logger = logging.getLogger(__name__)


def enviar_alerta_whatsapp(telefone, mensagem):
    if settings.WHATSAPP_API_URL and settings.WHATSAPP_API_TOKEN:
        headers = {"Authorization": f"Bearer {settings.WHATSAPP_API_TOKEN}"}
        payload = {"to": telefone, "message": mensagem}
        try:
            response = requests.post(
                settings.WHATSAPP_API_URL, json=payload, headers=headers, timeout=5
            )
            response.raise_for_status()
            return True
        except requests.RequestException as exc:
            logger.error("Falha ao enviar WhatsApp para %s: %s", telefone, exc)
            return False

    logger.info("[SIMULAÇÃO WHATSAPP] Para: %s | Mensagem: %s", telefone, mensagem)
    return True
