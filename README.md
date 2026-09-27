# api-projeto-f1

API FastAPI moderna.

## Rodar local

```bash
cp .env.example .env
uv sync --group dev
uv run uvicorn app.main:app --reload
```

Docs: http://localhost:8000/docs

## Testes

```bash
uv run pytest -q
```

## Docker

```bash
docker compose up --build
```

python-jose -> pyjwt
passlib -> pwdlib
