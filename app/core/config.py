from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "api-projeto-f1"
    debug: bool = True
    api_v1_prefix: str = "/api/v1"

    # CORS (comma-separated via env: CORS_ORIGINS='["http://localhost:3000"]')
    cors_origins: list[str] = ["*"]

    # Banco (ex: postgresql+psycopg://user:pass@db:5432/appdb)
    database_url: str = "sqlite:///./app.db"


settings = Settings()
