from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "api-projeto-f1"
    debug: bool = True
    cors_origins: list[str] = ["*"]
    database_url: str = "sqlite:///./app.db"


settings = Settings()
