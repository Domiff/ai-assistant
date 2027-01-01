from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings as _BaseSettings, SettingsConfigDict

BASE_DIR: Path = Path(__file__).parent.parent.parent


class BaseSettings(_BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env", env_file_encoding="utf-8", extra="ignore"
    )


class AppSettings(BaseSettings):
    IS_DEBUG: bool = Field(default=True)
    APP_NAME: str = "AI"
    APP_TITLE: str = "AI API"
    APP_VERSION: str = "1"


class DBSettings(BaseSettings):
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432
    DB_ECHO: bool = False

    @property
    def url(self) -> str:
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}"
            f"@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )


class AISettings(BaseSettings):
    AI_EMBEDDING_MODEL: str
    AI_EMBEDDING_API_KEY: str
    AI_EMBEDDING_PROVIDER: str
    AI_CHAT_MODEL: str
    AI_CHAT_API_KEY: str
    AI_CHAT_PROVIDER: str
    AI_DIMENSIONS: int
    AI_CHUNK_SIZE: int
    AI_CHUNK_OVERLAP: int
    AI_MAX_DISTANCE: float


class Settings:
    app: AppSettings = AppSettings()
    db: DBSettings = DBSettings()
    ai: AISettings = AISettings()


settings = Settings()
