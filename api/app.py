"""
API FastAPI para o Agente REACT - Supermercado.
Expõe o agente via REST para acesso web/mobile.
"""

import os
import sys
from contextlib import asynccontextmanager
from pathlib import Path

# Adiciona o diretório raiz ao path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

# Variáveis globais do agente
_agente = None


def get_agente():
    """Retorna instância singleton do agente."""
    global _agente
    if _agente is None:
        from config import configurar_ambiente

        configurar_ambiente()
        from agente_react import AgenteReactSupermercado

        _agente = AgenteReactSupermercado()
    return _agente


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Inicializa o agente na startup (lazy) e limpa na shutdown."""
    yield
    global _agente
    _agente = None


app = FastAPI(
    title="Agente REACT Supermercado",
    description="API do assistente de supermercado com levantamento, inventário e atendimento ao cliente",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir frontend estático
FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
if FRONTEND_DIR.exists():
    app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    success: bool = True


class HealthResponse(BaseModel):
    status: str
    agent_ready: bool


@app.get("/api/health", response_model=HealthResponse)
async def health():
    """Verifica se a API e o agente estão prontos."""
    try:
        agente = get_agente()
        return {"status": "ok", "agent_ready": agente is not None}
    except Exception as e:
        return {"status": "error", "agent_ready": False}


@app.post("/api/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Envia mensagem ao agente e retorna a resposta."""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Mensagem vazia")

    try:
        agente = get_agente()
        resposta = agente.call(request.message.strip())
        return {"response": resposta, "success": True}
    except ValueError as e:
        raise HTTPException(status_code=503, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    """Serve o frontend."""
    index_path = FRONTEND_DIR / "index.html"
    if index_path.exists():
        return FileResponse(index_path)
    return {"message": "Agente REACT API", "docs": "/docs"}


@app.get("/health")
async def health_redirect():
    """Alias para /api/health."""
    return await health()
