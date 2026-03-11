"""
Agente REACT - Supermercado
Ponto de entrada principal.
"""

from config import configurar_ambiente

configurar_ambiente()

from agente_react import RunReactAgent, loop_interativo


def main():
    """Executa o loop interativo do agente."""
    loop_interativo()


if __name__ == "__main__":
    main()
