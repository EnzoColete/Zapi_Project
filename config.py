"""
Carrega e valida as variáveis de ambiente usadas pelo projeto.

Todas as credenciais ficam em um arquivo .env (nunca commitado no git).
Veja .env.example para o modelo das variáveis necessárias.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class ConfigError(Exception):
    """Erro de configuração: variável de ambiente obrigatória ausente."""


def _get_env(name: str, required: bool = True, default: str = None) -> str:
    value = os.getenv(name, default)
    if required and not value:
        raise ConfigError(
            f"Variável de ambiente obrigatória não definida: {name}. "
            f"Confira se ela existe no seu arquivo .env."
        )
    return value


# Supabase
SUPABASE_URL = _get_env("SUPABASE_URL")
SUPABASE_KEY = _get_env("SUPABASE_KEY")
SUPABASE_TABLE = _get_env("SUPABASE_TABLE", required=False, default="contacts")

# Z-API
ZAPI_INSTANCE_ID = _get_env("ZAPI_INSTANCE_ID")
ZAPI_TOKEN = _get_env("ZAPI_TOKEN")
ZAPI_CLIENT_TOKEN = _get_env("ZAPI_CLIENT_TOKEN", required=False, default=None)

# Geral
MAX_CONTACTS = int(_get_env("MAX_CONTACTS", required=False, default="3"))
