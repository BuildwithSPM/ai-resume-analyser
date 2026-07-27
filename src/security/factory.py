from security.providers.env_provider import (
    EnvironmentSecretProvider,
)


def create_secret_provider():

    return EnvironmentSecretProvider()