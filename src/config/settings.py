import os
from dotenv import load_dotenv

from config.ai_config import AIConfig
from config.cache_config import CacheConfig
from config.app_config import AppConfig

# Load variables from .env into the environment.
# This allows configuration values to be provided from a .env file.
load_dotenv()

from security.secret_manager import (
    secret_manager,
)

api_key = secret_manager.get_secret(
    "OPENAI_API_KEY"
)
#OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")  # OpenAI API key for authentication

MODEL_NAME = os.getenv(
    "OPENAI_MODEL",
    "gpt-5.5"
)  # model name used when calling the AI provider

embedding_model = os.getenv(
    "OPENAI_EMBEDDING_MODEL",
    "text-embedding-3-small"
)  # model used for embedding requests


def to_bool(value: str) -> bool:
    """Convert a string to a boolean.

    Only the string "true" (case-insensitive) returns True.
    """
    return value.lower() == "true"


def load_app_config() -> AppConfig:
    """Load application configuration from environment variables."""
    return AppConfig(
        app_name=os.getenv("APP_NAME", "AI Resume Analyzer"),
        environment=os.getenv("ENVIRONMENT", "development"),
        debug=to_bool(os.getenv("DEBUG", "false")),
        version=os.getenv("VERSION", "1.0.0"),
    )

def load_ai_config() -> AIConfig:
    """Load AI provider configuration from environment variables."""
    return AIConfig(
        provider=os.getenv("AI_PROVIDER", "openai"),
        model=os.getenv("OPENAI_MODEL", "gpt-5.5"),
        temperature=float(os.getenv("AI_TEMPERATURE", "0.2")),
        top_p=float(os.getenv("AI_TOP_P", "1.0")),
        max_output_tokens=int(os.getenv("AI_MAX_OUTPUT_TOKENS", "2000")),
        request_timeout=int(os.getenv("AI_REQUEST_TIMEOUT", "30")),
    )

def load_cache_config() -> CacheConfig:
    """Load cache configuration and defaults from environment variables."""
    return CacheConfig(
        enabled=to_bool(os.getenv("CACHE_ENABLED", "true")),
        ttl_seconds=int(os.getenv("CACHE_TTL_SECONDS", "86400")),
    )

app = load_app_config()
ai = load_ai_config()
cache = load_cache_config()