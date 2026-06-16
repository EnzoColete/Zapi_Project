import logging
from typing import Dict, List

from supabase import Client, create_client

import config

logger = logging.getLogger(__name__)


def _get_client() -> Client:
    return create_client(config.SUPABASE_URL, config.SUPABASE_KEY)


def get_contacts(limit: int = 3) -> List[Dict]:
    client = _get_client()

    try:
        response = (
            client.table(config.SUPABASE_TABLE)
            .select("id, nome, telefone")
            .order("id")
            .limit(limit)
            .execute()
        )
    except Exception as exc:
        logger.error("Falha ao consultar contatos no Supabase: %s", exc)
        raise

    contatos = response.data or []
    logger.info("Encontrado(s) %d contato(s) no Supabase.", len(contatos))
    return contatos
