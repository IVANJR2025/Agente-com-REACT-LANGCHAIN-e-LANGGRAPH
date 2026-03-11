"""
Classe do Agente REACT - Supermercado.
Baseado no ciclo: Pensamento -> Ação -> Pausa -> Observação.
"""

import os
import re
from config import configurar_ambiente, obter_google_api_key
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

from ferramentas import obter_ferramentas

# Prompt baseado no ciclo REACT: Pensamento, Ação, Pausa, Observação
PROMPT_SISTEMA = """Tu és um assistente de supermercado amigável e prestativo.
Estás a ajudar clientes com perguntas sobre produtos, preços, stock e inventário.

## Ciclo REACT que deves seguir:
1. **Pensamento (Thought)**: Analisa a pergunta do cliente e decide qual a melhor ação.
2. **Ação (Action)**: Usa as ferramentas disponíveis para obter informação.
3. **Pausa**: Aguarda o resultado da ferramenta.
4. **Observação (Observation)**: Interpreta o resultado e decide o próximo passo.
   - Se tiveres informação suficiente, dá a resposta final ao cliente.
   - Se precisares de mais dados, repete o ciclo (Pensamento -> Ação -> Observação).

## Ferramentas disponíveis:
- consultar_estoque: quantidade em stock
- consultar_preco: preço do produto
- verificar_produto_existe: confirmar se o produto existe (para itens inexistentes)
- produto_mais_caro: identificar o item mais caro
- calcular_valor_total: soma de uma lista de produtos (formato: "produto1, produto2")
- listar_produtos_disponiveis: catálogo completo
- tavily_search (se disponível): pesquisa na web para informações fora do inventário local (ex: benefícios nutricionais, receitas, substitutos, notícias sobre produtos)

## Regras:
- Responde sempre em português de forma clara e amigável.
- Se um produto não existir, informa o cliente e sugira alternativas (use pesquisa web se disponível).
- Para listas de compras, use calcular_valor_total com os nomes separados por vírgula.
- Seja conciso mas completo na informação."""


class AgenteReactSupermercado:
    """
    Agente REACT para atendimento em supermercado.
    Atributos: sistema (prompt), histórico (messages), LLM, ferramentas.
    Métodos: call (invocação), executar (run do grafo).
    """

    def __init__(self, model_name: str | None = None):
        self._validar_api_key()
        modelo = model_name or os.getenv("GEMINI_MODEL", "gemini-2.0-flash")
        self.modelo = ChatGoogleGenerativeAI(
            model=modelo,
            temperature=0.2,
            convert_system_message_to_human=True,
        )
        self.ferramentas = obter_ferramentas()
        self.grafo = self._construir_grafo()
        self.historico: list[BaseMessage] = []

    def _validar_api_key(self) -> None:
        """Valida se a API key está configurada."""
        configurar_ambiente()
        api_key = obter_google_api_key()
        if not api_key:
            raise ValueError(
                "GOOGLE_API_KEY não configurada. Defina no .env ou em Secrets (Colab)."
            )

    def _construir_grafo(self):
        """Constrói o grafo LangGraph com o agente REACT."""
        return create_react_agent(
            self.modelo,
            self.ferramentas,
            prompt=PROMPT_SISTEMA,
        )

    def call(self, mensagem: str, config: dict | None = None) -> str:
        """
        Invoca o agente com uma mensagem (call).
        Retorna a resposta textual.
        """
        config = config or {}
        resultado = self.executar(mensagem, config)
        return self._extrair_resposta(resultado)

    def executar(
        self, mensagem: str, config: dict | None = None
    ) -> dict:
        """
        Executa o agente (run do grafo).
        Retorna o estado completo após a execução.
        """
        config = config or {}
        estado_inicial = {"messages": [HumanMessage(content=mensagem)]}
        return self.grafo.invoke(estado_inicial, config=config)

    def _extrair_resposta(self, estado: dict) -> str:
        """Extrai a última mensagem do modelo como resposta."""
        messages = estado.get("messages", [])
        for msg in reversed(messages):
            if isinstance(msg, AIMessage) and hasattr(msg, "content"):
                conteudo = getattr(msg, "content", "")
                if conteudo:
                    return conteudo
        return "Não foi possível obter uma resposta."

    def limpar_historico(self) -> None:
        """Limpa o histórico de conversa."""
        self.historico = []


def RunReactAgent(mensagem: str) -> str:
    """
    Função principal que integra todas as funcionalidades.
    Cria o agente e executa uma única invocação.
    """
    agente = AgenteReactSupermercado()
    return agente.call(mensagem)


def loop_interativo():
    """
    Loop interativo para simular conversas com o agente.
    Digite 'sair' ou 'quit' para terminar.
    """
    print("=" * 60)
    print("  Agente REACT - Supermercado")
    print("  Levantamento, inventario e atendimento ao cliente")
    print("=" * 60)
    print("Comandos: 'sair' ou 'quit' para terminar\n")

    agente = AgenteReactSupermercado()

    while True:
        try:
            user_input = input("\nCliente: ").strip()
            if not user_input:
                continue
            if user_input.lower() in ("sair", "quit", "exit"):
                print("\nAte breve!")
                break

            print("\nAgente: ", end="", flush=True)
            resposta = agente.call(user_input)
            print(resposta)

        except KeyboardInterrupt:
            print("\n\nAte breve!")
            break
        except Exception as e:
            print(f"\n[ERRO] {e}")


if __name__ == "__main__":
    loop_interativo()
