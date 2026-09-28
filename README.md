# F1 API

API em FastAPI para servir dados de Fórmula 1: pilotos, equipes, circuitos, corridas, temporadas e resultados.

## Stack

- FastAPI + Uvicorn
- SQLAlchemy 2.0 + SQLModel + Alembic
- Pydantic / pydantic-settings
- PostgreSQL (prod/docker) / SQLite (dev local)
- PyJWT + pwdlib (auth)
- Docker Compose
- pytest + ruff

### Futuro

- Redis
- Nginx

## Estrutura

```
app/
  api/v1/routes/   # rotas versionadas
  core/            # config, database, security
  db/              # Base, engine, SessionLocal
  models/          # entidades SQLModel/SQLAlchemy
  schemas/         # contratos Pydantic
  services/        # regra de negócio
main.py            # shim para rodar local
tests/             # testes
```

Camadas: `routes -> services -> models/schemas -> db`. Rotas não acessam o banco direto; regra de negócio fica em `services`.

## Configuração

```bash
cp .env.example .env
```

Variáveis (`app/core/config.py`):

| Var | Default |
|-----|---------|
| `APP_NAME` | `api-projeto-f1` |
| `DEBUG` | `true` |
| `DATABASE_URL` | `sqlite:///./app.db` |
| `CORS_ORIGINS` | `["*"]` |

Para Postgres:

```
DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5432/appdb
```

## Rodar local

```bash
uv sync --group dev
uv run uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Docs: http://127.0.0.1:8000/docs

## Rodar com Docker

```bash
docker compose up --build
```

Sobe `api` (porta 8000) + `db` (Postgres 16, porta 5432). A API usa `DATABASE_URL=postgresql+psycopg://postgres:postgres@db:5432/appdb` dentro do compose.

## Testes e lint

```bash
uv run pytest -q
uv run ruff check .
```

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | `/` | Health raiz |
| GET | `/api/v1/health` | Health versionado |

Endpoints de domínio planejados (ainda não implementados): `/drivers`, `/teams`, `/circuits`, `/races`, `/seasons`, `/standings`.
