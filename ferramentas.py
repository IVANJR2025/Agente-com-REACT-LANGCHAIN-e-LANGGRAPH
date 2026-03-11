"""
Ferramentas do agente REACT - Supermercado.
Consulta de estoque, preço, tratamento de itens inexistentes,
produto mais caro, valor total da lista e pesquisa web (Tavily).
"""

from langchain_core.tools import tool
from supermercado_data import INVENTARIO, obter_produto

# Tavily Search (opcional - requer TAVILY_API_KEY)
_tavily_tool = None


def _obter_tavily_search():
    """Retorna a ferramenta Tavily Search se a API key estiver configurada."""
    global _tavily_tool
    if _tavily_tool is not None:
        return _tavily_tool
    try:
        import os
        if os.getenv("TAVILY_API_KEY"):
            from langchain_tavily import TavilySearch
            _tavily_tool = TavilySearch(max_results=5, topic="general")
            return _tavily_tool
    except ImportError:
        pass
    return None


@tool
def consultar_estoque(produto: str) -> str:
    """
    Consulta a quantidade disponível em estoque de um produto.
    Retorna a quantidade ou mensagem se o produto não existir.
    """
    dados = obter_produto(produto)
    if dados is None:
        return f"[NAO ENCONTRADO] Produto '{produto}' nao encontrado no supermercado. Verifique o nome ou consulte a lista de produtos disponiveis."
    return f"{produto.capitalize()}: {dados['estoque']} unidades em estoque."


@tool
def consultar_preco(produto: str) -> str:
    """
    Consulta o preço de um produto.
    Retorna o preço em euros ou mensagem se o produto não existir.
    """
    dados = obter_produto(produto)
    if dados is None:
        return f"[NAO ENCONTRADO] Produto '{produto}' nao encontrado no supermercado. Verifique o nome ou consulte a lista de produtos disponiveis."
    return f"{produto.capitalize()}: {dados['preco']:.2f} EUR"


@tool
def verificar_produto_existe(produto: str) -> str:
    """
    Verifica se um produto existe no supermercado.
    Útil para tratar casos de itens inexistentes antes de outras consultas.
    """
    dados = obter_produto(produto)
    if dados is None:
        return f"[NAO EXISTE] O produto '{produto}' NAO existe no supermercado."
    return f"[EXISTE] O produto '{produto}' existe. Preco: {dados['preco']:.2f} EUR, Estoque: {dados['estoque']} unidades."


@tool
def produto_mais_caro() -> str:
    """
    Identifica o produto mais caro do supermercado.
    Útil quando o cliente pergunta qual é o item mais caro.
    """
    if not INVENTARIO:
        return "O inventário está vazio."
    mais_caro = max(INVENTARIO.items(), key=lambda x: x[1]["preco"])
    return f"Produto mais caro: {mais_caro[0].capitalize()} - {mais_caro[1]['preco']:.2f} EUR"


@tool
def calcular_valor_total(lista_produtos: str) -> str:
    """
    Calcula o valor total de uma lista de produtos.
    Aceita nomes separados por vírgula (ex: "leite, pão, manteiga").
    Produtos inexistentes são informados mas não entram no total.
    """
    itens = [p.strip() for p in lista_produtos.split(",") if p.strip()]
    if not itens:
        return "Nenhum produto na lista. Formato: 'produto1, produto2, produto3'"

    total = 0.0
    inexistentes = []
    detalhes = []

    for produto in itens:
        dados = obter_produto(produto)
        if dados:
            total += dados["preco"]
            detalhes.append(f"  • {produto}: {dados['preco']:.2f} €")
        else:
            inexistentes.append(produto)

    resultado = []
    if detalhes:
        resultado.append("Itens encontrados:")
        resultado.extend(detalhes)
        resultado.append(f"\nValor total: {total:.2f} EUR")
    if inexistentes:
        resultado.append(f"\nProdutos nao encontrados: {', '.join(inexistentes)}")

    return "\n".join(resultado) if resultado else "Nenhum produto válido na lista."


@tool
def listar_produtos_disponiveis() -> str:
    """
    Lista todos os produtos disponíveis no supermercado com preço e estoque.
    Útil quando o cliente quer ver o catálogo completo.
    """
    if not INVENTARIO:
        return "O inventário está vazio."

    linhas = ["Produtos disponiveis:\n"]
    for nome, dados in sorted(INVENTARIO.items(), key=lambda x: x[0]):
        linhas.append(f"  • {nome}: {dados['preco']:.2f} € (estoque: {dados['estoque']})")
    return "\n".join(linhas)


def obter_ferramentas():
    """Retorna a lista de ferramentas para o agente."""
    ferramentas = [
        consultar_estoque,
        consultar_preco,
        verificar_produto_existe,
        produto_mais_caro,
        calcular_valor_total,
        listar_produtos_disponiveis,
    ]
    tavily = _obter_tavily_search()
    if tavily:
        ferramentas.append(tavily)
    return ferramentas
