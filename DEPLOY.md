# Deploy na Nuvem - Agente REACT Supermercado

Este guia descreve como colocar a aplicação no ar em diferentes plataformas de nuvem.

## Pré-requisitos

- Conta com `GOOGLE_API_KEY` configurada
- (Opcional) `TAVILY_API_KEY` para pesquisa web
- Docker instalado localmente (para build)

## Build da Imagem

```bash
docker build -t agente-supermercado:latest .
```

## Execução Local com Docker

```bash
# Com docker-compose (usa .env)
docker-compose up -d

# Aceder em http://localhost:8000
```

Ou com `docker run`:

```bash
docker run -d -p 8000:8000 \
  -e GOOGLE_API_KEY="sua_chave" \
  -e TAVILY_API_KEY="sua_chave_tavily" \
  --name agente \
  agente-supermercado:latest
```

## Deploy na Nuvem

### Google Cloud Run

1. Ative a API Cloud Run e Container Registry
2. Build e push da imagem:

```bash
gcloud builds submit --tag gcr.io/SEU_PROJETO/agente-supermercado
```

3. Deploy:

```bash
gcloud run deploy agente-supermercado \
  --image gcr.io/SEU_PROJETO/agente-supermercado \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated \
  --set-env-vars "GOOGLE_API_KEY=xxx,TAVILY_API_KEY=xxx"
```

### Railway

1. Aceda a [railway.app](https://railway.app) e inicie sessão
2. **New Project** → **Deploy from GitHub repo**
3. Conecte o repositório e escolha o branch
4. O Railway deteta o `Dockerfile` automaticamente
5. Em **Variables**, adicione:
   - `GOOGLE_API_KEY` = sua chave Google
   - `TAVILY_API_KEY` = sua chave Tavily (opcional)
6. Em **Settings** → **Networking**, clique em **Generate Domain** para obter o URL público
7. O deploy inicia automaticamente; aguarde 2–3 minutos

**Nota:** O Railway define `PORT` automaticamente; a aplicação usa-o.

### Render

1. Em [render.com](https://render.com), crie **Web Service**
2. Conecte o repositório Git
3. Tipo: **Docker**
4. Em **Environment**, adicione `GOOGLE_API_KEY` e `TAVILY_API_KEY`
5. Deploy

### Fly.io

```bash
fly launch
fly secrets set GOOGLE_API_KEY=xxx
fly secrets set TAVILY_API_KEY=xxx
fly deploy
```

### AWS (ECS / App Runner)

- **App Runner**: Importe a imagem do ECR ou use repositório Git com Dockerfile
- **ECS Fargate**: Crie task definition com a imagem e configure env vars no serviço

### Azure Container Instances

```bash
az container create \
  --resource-group meu-rg \
  --name agente-supermercado \
  --image agente-supermercado:latest \
  --ports 8000 \
  --environment-variables GOOGLE_API_KEY=xxx TAVILY_API_KEY=xxx
```

## Variáveis de Ambiente

| Variável         | Obrigatório | Descrição                    |
|-----------------|-------------|------------------------------|
| GOOGLE_API_KEY  | Sim         | Chave API Gemini             |
| TAVILY_API_KEY  | Não         | Chave Tavily (pesquisa web)  |
| GEMINI_MODEL    | Não         | Modelo (default: gemini-2.0-flash) |

## Porta

A aplicação expõe a porta **8000**. Configure o serviço de cloud para mapear o tráfego HTTP para esta porta.

## Responsividade

A interface foi desenhada para funcionar em:

- **Smartphones** – layout adaptado, input fixo na base, sugestões em coluna
- **Tablets e notebooks** – largura máxima 900px, sombras suaves
- **Desktops** – centralizado, área de chat ampla
