import logging

import config
from services.supabase_service import get_contacts
from services.zapi_service import enviar_mensagem

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("envio.log", encoding="utf-8"),
    ],
)

logger = logging.getLogger(__name__)


def montar_mensagem(nome: str) -> str:
    return f"Olá, {nome} tudo bem com você?"


def main() -> None:
    logger.info("Iniciando envio de mensagens via Z-API...")

    try:
        contatos = get_contacts(limit=config.MAX_CONTACTS)
    except Exception:
        logger.error("Não foi possível obter os contatos do Supabase. Abortando.")
        return

    if not contatos:
        logger.warning("Nenhum contato encontrado na tabela '%s'.", config.SUPABASE_TABLE)
        return

    sucesso = 0
    falha = 0

    for contato in contatos:
        nome = contato.get("nome") or "amigo(a)"
        telefone = contato.get("telefone")

        if not telefone:
            logger.warning("Contato '%s' sem telefone cadastrado, pulando.", nome)
            falha += 1
            continue

        mensagem = montar_mensagem(nome)
        logger.info("Enviando para %s (%s): %s", nome, telefone, mensagem)

        if enviar_mensagem(telefone, mensagem):
            sucesso += 1
        else:
            falha += 1

    logger.info("Execução finalizada. Sucesso: %d | Falha: %d", sucesso, falha)


if __name__ == "__main__":
    main()
