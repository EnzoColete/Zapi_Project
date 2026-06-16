import logging
import re

import requests

import config

logger = logging.getLogger(__name__)

ZAPI_BASE_URL = "https://api.z-api.io"


def _normalizar_telefone(telefone: str) -> str:
    return re.sub(r"\D", "", telefone or "")


def enviar_mensagem(telefone: str, mensagem: str) -> bool:
    numero = _normalizar_telefone(telefone)
    if not numero:
        logger.warning("Telefone inválido ou vazio, envio ignorado.")
        return False

    url = (
        f"{ZAPI_BASE_URL}/instances/{config.ZAPI_INSTANCE_ID}"
        f"/token/{config.ZAPI_TOKEN}/send-text"
    )

    headers = {"Content-Type": "application/json"}
    if config.ZAPI_CLIENT_TOKEN:
        headers["Client-Token"] = config.ZAPI_CLIENT_TOKEN

    payload = {"phone": numero, "message": mensagem}

    try:
        resposta = requests.post(url, json=payload, headers=headers, timeout=15)
    except requests.RequestException as exc:
        logger.error("Erro de conexão ao chamar a Z-API para %s: %s", numero, exc)
        return False

    if resposta.status_code in (200, 201):
        logger.info("Mensagem enviada com sucesso para %s.", numero)
        return True

    logger.error(
        "Falha ao enviar mensagem para %s. Status: %s | Resposta: %s",
        numero,
        resposta.status_code,
        resposta.text,
    )
    return False
