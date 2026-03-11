# Agente REACT Supermercado - Imagem Docker
# Multi-stage para imagem final leve

FROM python:3.11-slim as builder

WORKDIR /app

# Instalar dependências
COPY requirements.txt .
RUN pip install --no-cache-dir --user -r requirements.txt

# ===== Imagem final =====
FROM python:3.11-slim

WORKDIR /app

# Copiar pacotes Python do builder
COPY --from=builder /root/.local /root/.local
ENV PATH=/root/.local/bin:$PATH

# Copiar código da aplicação
COPY api/ ./api/
COPY frontend/ ./frontend/
COPY agente_react.py config.py ferramentas.py supermercado_data.py ./
COPY run_api.py .

# Variáveis de ambiente esperadas em runtime:
# GOOGLE_API_KEY (obrigatório)
# TAVILY_API_KEY (opcional)
# GEMINI_MODEL (opcional, default: gemini-2.0-flash)
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=90s --retries=3 \
    CMD python -c "import os,urllib.request; urllib.request.urlopen('http://localhost:'+os.environ.get('PORT','8000')+'/api/health')" || exit 1

CMD ["python", "run_api.py"]
