from security.factory import create_secret_provider
from security.providers.env_provider import (
    EnvironmentSecretProvider,
)

from security.validator import (
    validate_secret,
)

class SecretManager:

    def __init__(self,provider=None):

        self._provider = provider or create_secret_provider()

    def get_secret(
        self,
        name: str,
    ) -> str:

        value = self._provider.get_secret(name)
        validate_secret(
            name,
            value,
        )
        return value


secret_manager = SecretManager()