from typing import final

from pydantic_settings import BaseSettings, SettingsConfigDict


@final
class AppSettings(BaseSettings):
    """Application settings."""

    IMAGE_URL: str
    REQUEST_COUNT: int = 10
    REQUEST_TIMEOUT_SECONDS: float = 60.0
    USER_AGENT: str = "easy-speed-meter/0.1.0"

    model_config = SettingsConfigDict(env_file="src/.env", env_file_encoding="utf-8")


settings = AppSettings()  # type: ignore
