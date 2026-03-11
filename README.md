# Agente REACT - Supermercado

Agente de IA baseado no paradigma **REACT** (Reasoning + Acting) para atendimento em supermercado. Realiza levantamento e inventário de produtos, consulta preços e estoque, trata itens inexistentes e interage com clientes.

## Requisitos (conforme PDF)

- ✅ Pacotes: OS, RE, Google, LangGraph, Typing
- ✅ API Keys via `.env` (ou Secrets no Colab)
- ✅ Teste "Hello World" de conexão
- ✅ Classe do agente com atributos de sistema, histórico e funções `call` e `executar`
- ✅ Prompt baseado no ciclo: **Pensamento → Ação → Pausa → Observação**
- ✅ Ferramentas: consulta estoque, preço, tratamento de itens inexistentes
- ✅ Funções adicionais: produto mais caro, valor total de lista
- ✅ Integração em `RunReactAgent` e loop interativo

## Instalação

```bash
pip install -r requirements.txt
```

## Configuração

1. Copie o ficheiro de exemplo:
   ```bash
   copy .env.example .env
   ```

2. Obtenha uma API key em [Google AI Studio](https://aistudio.google.com/apikey)

3. Edite o `.env` e defina:
   ```
   GOOGLE_API_KEY=sua_chave_aqui
   ```

### No Google Colab

Use **Secrets** (ícone de cadeado) em vez de `.env`:
- Adicione `GOOGLE_API_KEY` com o valor da sua chave

## Utilização

### Aplicação Web (recomendado)

Interface responsiva para smartphones, tablets e desktops:

```bash
python run_api.py
```

Aceda a **http://localhost:8000**

### Docker

```bash
docker-compose up -d
# http://localhost:8000
```

Ver [DEPLOY.md](DEPLOY.md) para deploy na nuvem (Cloud Run, Railway, Render, etc.).

### Testar conexão (Hello World)

```bash
python hello_world.py
```

### Loop interativo (terminal)

```bash
python main.py
```

### Uso programático

```python
from agente_react import RunReactAgent

resposta = RunReactAgent("Qual o preço do leite?")
print(resposta)
```

## Estrutura do Projeto

```
.
├── api/
│   └── app.py           # API FastAPI
├── frontend/
│   ├── index.html       # Interface web
│   ├── css/style.css
│   └── js/app.js
├── main.py              # Loop interativo (terminal)
├── run_api.py           # Servidor web
├── agente_react.py      # Classe do agente REACT
├── ferramentas.py       # Ferramentas (estoque, preço, etc.)
├── supermercado_data.py # Inventário simulado
├── Dockerfile           # Container para nuvem
├── docker-compose.yml
├── railway.json         # Config Railway
├── DEPLOY.md            # Instruções de deploy
└── requirements.txt
```

## Ferramentas Disponíveis

| Ferramenta | Descrição |
|------------|-----------|
| `consultar_estoque` | Quantidade em stock |
| `consultar_preco` | Preço do produto |
| `verificar_produto_existe` | Confirma existência (itens inexistentes) |
| `produto_mais_caro` | Identifica o item mais caro |
| `calcular_valor_total` | Soma de uma lista (ex: "leite, pão, manteiga") |
| `listar_produtos_disponiveis` | Catálogo completo |
| `tavily_search` | Pesquisa web (info nutricional, receitas, etc.) *requer TAVILY_API_KEY* |

## Tavily Search (Opcional)

Para permitir ao agente pesquisar na web (ex: benefícios de produtos, receitas, alternativas), configure `TAVILY_API_KEY` no `.env`:

1. Crie conta em [Tavily](https://app.tavily.com/sign-in)
2. Gere uma API key
3. Adicione ao `.env`: `TAVILY_API_KEY=sua_chave_tavily`

O agente usará a pesquisa web automaticamente quando útil para responder ao cliente. Sem a chave, funciona normalmente com o inventário local.

## Exemplos de Perguntas

- "Qual o preço do leite?"
- "Têm iogurte em stock?"
- "Quanto custam leite, pão e manteiga no total?"
- "Qual é o produto mais caro?"
- "O produto xyz existe?"
- "Quais os benefícios do azeite?" (com Tavily)
