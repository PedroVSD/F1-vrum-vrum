FROM python:3.14-slim

# Criar um diretório para o app user
# RUN mkdir -p /home/app

# Criar um usuário para app user -> Bom para configurações de outros servidores como nginx
# RUN groupadd app && useradd -g app app

WORKDIR /code

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

COPY pyproject.toml uv.lock* ./
RUN uv sync --frozen --no-dev

COPY . .

EXPOSE 8000
CMD ["uv", "run", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
