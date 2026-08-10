from abc import ABC
from abc import abstractmethod


class SecretProvider(ABC):

    @abstractmethod
    def get_secret(
        self,
        name: str,
    ) -> str:
        """
        Retrieve a secret.
        """