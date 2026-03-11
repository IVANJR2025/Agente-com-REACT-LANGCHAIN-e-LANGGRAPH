"""
Configuração de API Keys.
Suporta .env (local) e Secrets (Google Colab).
"""

import os

from dotenv import load_dotenv

load_dotenv()


def obter_tavily_api_key() -> str | None:
    """
    Obtém TAVILY_API_KEY de .env ou Secrets (Colab).
    """
    key = os.getenv("TAVILY_API_KEY")
    if key and key != "sua_chave_tavily_aqui":
        return key
    try:
        from google.colab import userdata
        return userdata.get("TAVILY_API_KEY")
    except ImportError:
        pass
    return None


def obter_google_api_key() -> str | None:
    """
    Obtém GOOGLE_API_KEY de .env ou Secrets (Colab).
    """
    # 1. Tentar variável de ambiente (.env)
    key = os.getenv("GOOGLE_API_KEY")
    if key and key != "sua_chave_api_google_aqui":
        return key

    # 2. Tentar Google Colab Secrets
    try:
        from google.colab import userdata
        return userdata.get("GOOGLE_API_KEY")
    except ImportError:
        pass

    return None


def configurar_ambiente():
    """Garante que GOOGLE_API_KEY e TAVILY_API_KEY estão em os.environ."""
    key = obter_google_api_key()
    if key:
        os.environ["GOOGLE_API_KEY"] = key
    tavily_key = obter_tavily_api_key()
    if tavily_key:
        os.environ["TAVILY_API_KEY"] = tavily_key
