"""
Teste "Hello World" - Verifica configuração das API Keys.
Execute após configurar o .env (ou Secrets no Colab).
"""

from config import obter_google_api_key


def testar_conexao() -> str:
    """
    Testa o acesso à API Google (Gemini).
    Retorna mensagem de sucesso ou erro.
    """
    api_key = obter_google_api_key()
    if not api_key:
        return "[ERRO] GOOGLE_API_KEY nao configurada. Copie .env.example para .env e defina a chave."

    try:
        from langchain_google_genai import ChatGoogleGenerativeAI

        model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
        resposta = model.invoke("Diz apenas: Hello World")
        texto = resposta.content if hasattr(resposta, "content") else str(resposta)
        return f"[OK] Conexao OK! Resposta: {texto}"
    except Exception as e:
        return f"[ERRO] Erro na conexao: {e}"


if __name__ == "__main__":
    print(testar_conexao())
