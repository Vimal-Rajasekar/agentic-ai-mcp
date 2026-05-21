"""Application configuration module."""

from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict


class Settings(BaseSettings):
    """
    Centralized application settings.

    Loads values from environment variables.
    """

    GROQ_API_KEY: str = ""

    MODEL_NAME: str

    CHROMA_DB_PATH: str

    REDIS_HOST: str
    REDIS_PORT: int

    LANGFUSE_PUBLIC_KEY: str
    LANGFUSE_SECRET_KEY: str
    LANGFUSE_HOST: str

    LOG_LEVEL: str = "INFO"

    ENVIRONMENT: str = "development"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )


settings = Settings()