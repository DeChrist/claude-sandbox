"""Runtime configuration loaded from .env / environment variables."""

from __future__ import annotations

from functools import lru_cache

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Config(BaseSettings):
    """Validated config for Anthropic API samples.

    Values are read from environment variables or a local .env file.
    Constructor kwargs override all other sources (useful in tests).
    """

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        populate_by_name=True,
    )

    api_key: str = Field(default="", validation_alias="ANTHROPIC_API_KEY")
    model: str = Field(
        default="claude-3-5-sonnet-20241022",
        validation_alias="ANTHROPIC_MODEL",
    )
    max_tokens: int = Field(
        default=1024,
        ge=1,
        le=8192,
        validation_alias="ANTHROPIC_MAX_TOKENS",
    )

    @field_validator("api_key")
    @classmethod
    def api_key_must_be_present(cls, v: str) -> str:
        if not v:
            raise ValueError(
                "ANTHROPIC_API_KEY is required. "
                "Set it in your .env file or as an environment variable."
            )
        return v


@lru_cache(maxsize=1)
def get_config() -> Config:
    """Return a cached, validated Config instance."""
    return Config()
