"""Application configuration loaded from environment variables."""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Typed settings for ResearchPilot AI.

    The API key is optional during setup so offline tests can run without
    credentials. Call require_openai_api_key() before an API request.
    """

    openai_api_key: SecretStr | None = None
    openai_model: str = "gpt-4.1-mini"
    app_env: str = "development"
    log_level: str = "INFO"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )

    def require_openai_api_key(self) -> str:
        """Return the API key or raise a clear configuration error."""
        if self.openai_api_key is None:
            raise RuntimeError(
                "OPENAI_API_KEY is not configured. Add it to your local .env "
                "file or set it as an environment variable."
            )

        value = self.openai_api_key.get_secret_value().strip()
        if not value:
            raise RuntimeError(
                "OPENAI_API_KEY is empty. Add a valid key to your local .env "
                "file or environment."
            )

        return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
