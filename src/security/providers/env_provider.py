import os

from security.providers.base_provider import SecretProvider


class EnvironmentSecretProvider(
    SecretProvider,
):

    def get_secret(
        self,
        name: str,
    ) -> str:

        value = os.getenv(name)

        if value is None:

            raise ValueError(
                f"Missing secret: {name}"
            )

        return value