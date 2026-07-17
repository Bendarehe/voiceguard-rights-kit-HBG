from typing import Literal

from pydantic import EmailStr, Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


def _blank_to_none(value: object) -> object:
    if isinstance(value, str) and not value.strip():
        return None
    return value


class Settings(BaseSettings):
    app_env: Literal["development", "test", "staging", "production"] = "development"
    n8n_rights_webhook_url: str | None = None
    n8n_complaints_webhook_url: str | None = None
    webhook_bearer_token: SecretStr | None = None
    webhook_timeout_seconds: float = Field(default=8.0, gt=0, le=30)
    default_dpo_email: EmailStr = "dpo@example.com"
    default_complaints_email: EmailStr = "reclamations@example.com"
    privacy_notice_url: str = "https://example.com/confidentialite-agent-vocal"
    human_transfer_number: str = Field(default="+33100000000", min_length=4, max_length=32)

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @field_validator(
        "n8n_rights_webhook_url",
        "n8n_complaints_webhook_url",
        "webhook_bearer_token",
        mode="before",
    )
    @classmethod
    def blank_optional_secrets_and_urls(cls, value: object) -> object:
        return _blank_to_none(value)

    @field_validator("n8n_rights_webhook_url", "n8n_complaints_webhook_url")
    @classmethod
    def webhook_url_must_be_https_or_localhost(cls, value: str | None) -> str | None:
        if value is None:
            return value
        allowed_dev_prefixes = ("http://localhost", "http://127.0.0.1")
        if value.startswith("https://") or value.startswith(allowed_dev_prefixes):
            return value
        raise ValueError("Webhook URLs must use HTTPS, except localhost development URLs.")


settings = Settings()
