# Deploy na nuvem

## Preparação para Render

Este projeto está estruturado para deployment em Render com três componentes:

- `checkout_service` como API FastAPI na porta 8001
- `payment_service` como API FastAPI na porta 8000
- `frontend` como site estático servido por Nginx

## Passos para publicação

1. Crie uma conta em https://render.com
2. Conecte o repositório GitHub
3. Crie um serviço web para `payment_service`:
   - Root: `payment_service`
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Crie um serviço web para `checkout_service`:
   - Root: `checkout_service`
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Crie um Static Site para `frontend`:
   - Root: `frontend`
   - Publish directory: `.`
   - Build command: `echo "No build needed"

## Ajustes de configuração

- Ao publicar o `checkout_service`, configure a variável de ambiente `PAYMENT_URL` apontando para a URL pública do `payment_service` no Render.

## Link de acesso

O link de acesso será informado após a publicação na plataforma Render.
