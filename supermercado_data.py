"""
Dados do supermercado - inventário e preços.
Base de dados simulada para o agente REACT.
"""

from typing import Dict, Optional

# Inventário do supermercado: {produto: {"preco": float, "estoque": int}}
INVENTARIO: Dict[str, dict] = {
    "leite": {"preco": 1.29, "estoque": 45},
    "pão": {"preco": 0.89, "estoque": 120},
    "manteiga": {"preco": 2.49, "estoque": 30},
    "queijo": {"preco": 4.99, "estoque": 25},
    "arroz": {"preco": 1.19, "estoque": 80},
    "feijão": {"preco": 1.49, "estoque": 60},
    "açúcar": {"preco": 0.99, "estoque": 50},
    "café": {"preco": 5.99, "estoque": 40},
    "azeite": {"preco": 8.99, "estoque": 35},
    "água": {"preco": 0.49, "estoque": 200},
    "sumo": {"preco": 2.29, "estoque": 55},
    "iogurte": {"preco": 1.09, "estoque": 70},
    "ovos": {"preco": 2.79, "estoque": 90},
    "massa": {"preco": 0.79, "estoque": 100},
    "atum": {"preco": 3.49, "estoque": 45},
    "chocolate": {"preco": 2.99, "estoque": 65},
    "bolachas": {"preco": 1.79, "estoque": 55},
    "cereais": {"preco": 3.29, "estoque": 40},
    "detergente": {"preco": 4.49, "estoque": 30},
    "papel higiénico": {"preco": 3.99, "estoque": 50},
}


# Aliases para aceitar variantes (ex: acucar -> açúcar)
_ALIASES = {
    "acucar": "açúcar",
    "agua": "água",
}


def obter_produto(nome: str) -> Optional[dict]:
    """Retorna dados do produto (normalizado) ou None se não existir."""
    nome_normalizado = nome.lower().strip()
    nome_normalizado = _ALIASES.get(nome_normalizado, nome_normalizado)
    return INVENTARIO.get(nome_normalizado)


def listar_produtos() -> Dict[str, dict]:
    """Retorna o inventário completo."""
    return INVENTARIO.copy()
