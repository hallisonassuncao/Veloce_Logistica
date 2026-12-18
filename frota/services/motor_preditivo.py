import logging
import requests
from django.conf import settings

logger = logging.getLogger(__name__)


def consultar_motor_preditivo(veiculo, telemetria):
    payload = {
        "veiculo_id": veiculo.id,
        "placa": veiculo.placa,
        "telemetria": {
            "temperatura_motor": float(telemetria.temperatura_motor),
            "consumo_medio": float(telemetria.consumo_medio),
            "codigo_erro_obd": telemetria.codigo_erro_obd or "",
            "quilometragem": float(telemetria.quilometragem_registro),
        },
    }

    if settings.PREDICTIVE_ENGINE_URL:
        headers = {"Authorization": f"Bearer {settings.PREDICTIVE_ENGINE_TOKEN}"}
        try:
            response = requests.post(
                settings.PREDICTIVE_ENGINE_URL, json=payload, headers=headers, timeout=5
            )
            response.raise_for_status()
            return response.json()
        except requests.RequestException as exc:
            logger.warning(
                "Motor preditivo externo indisponível (%s). Usando fallback local.", exc
            )

    temp = float(telemetria.temperatura_motor)
    erro = (telemetria.codigo_erro_obd or "").upper()

    if temp >= 100.0 or erro.startswith("P02"):
        return {
            "componente_risco": "motor",
            "probabilidade_falha": 87.4,
            "prioridade": "CRITICO",
            "prazo_estimado_dias": 3,
            "recomendacao": "Risco elevado de superaquecimento. Recomenda-se parada de segurança e inspeção do sistema de arrefecimento.",
            "notificar_whatsapp": True,
        }
    elif temp >= 92.0 or erro:
        return {
            "componente_risco": "sistema_mecanico",
            "probabilidade_falha": 58.0,
            "prioridade": "MODERADO",
            "prazo_estimado_dias": 10,
            "recomendacao": "Desgaste moderado detectado. Agendar revisão preventiva nos próximos 10 dias.",
            "notificar_whatsapp": False,
        }
    else:
        return {
            "componente_risco": "geral",
            "probabilidade_falha": 12.5,
            "prioridade": "PREVENTIVO",
            "prazo_estimado_dias": 45,
            "recomendacao": "Parâmetros normais. Manter plano regular de revisão.",
            "notificar_whatsapp": False,
        }
