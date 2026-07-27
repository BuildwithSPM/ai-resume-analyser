from config.settings import app
from config.settings import ai
from config.settings import cache


class ConfigurationError(Exception):
    """Raised when application configuration is invalid."""


def validate_app_configuration() -> None:
    """Validate application-specific settings."""

    if not app.app_name.strip():
        raise ConfigurationError(
            "APP_NAME cannot be empty."
        )

    if not app.version.strip():
        raise ConfigurationError(
            "APP_VERSION cannot be empty."
        )


def validate_ai_configuration() -> None:
    """Validate AI provider settings and numeric constraints."""

    if not ai.provider.strip():
        raise ConfigurationError(
            "AI_PROVIDER cannot be empty."
        )

    if not ai.model.strip():
        raise ConfigurationError(
            "OPENAI_MODEL cannot be empty."
        )

    if not 0 <= ai.temperature <= 2:
        raise ConfigurationError(
            "Temperature must be between 0 and 2."
        )

    if not 0 < ai.top_p <= 1:
        raise ConfigurationError(
            "Top P must be between 0 and 1."
        )

    if ai.max_output_tokens <= 0:
        raise ConfigurationError(
            "Maximum output tokens must be greater than zero."
        )

    if ai.request_timeout <= 0:
        raise ConfigurationError(
            "Request timeout must be greater than zero."
        )


def validate_cache_configuration() -> None:
    """Validate cache-specific configuration values."""

    if cache.ttl_seconds <= 0:
        raise ConfigurationError(
            "Cache TTL must be greater than zero."
        )


def validate_configuration() -> None:
    """Run all configuration validators."""

    validate_app_configuration()
    validate_ai_configuration()
    validate_cache_configuration()