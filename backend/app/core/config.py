from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import AnyHttpUrl, validator
from typing import Optional

class Settings(BaseSettings):
    APP_NAME: str = "Sentinel"
    APP_ENV: str = "development"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000

    DATABASE_URL: str
    # Sentinel API Configuration
    SENTINEL_API_BASE_URL: str = "https://live.corp8.cloud"

    # Streaming Configuration
    MAX_STREAM_WORKERS: int = 5
    STREAM_QUEUE_SIZE: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore"
    )

settings = Settings()
