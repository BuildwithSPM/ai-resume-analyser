from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.retrieval import RetrievedContext


class ContextBuilder(ABC):
    """
    Defines the contract for transforming retrieved contexts
    into a representation suitable for prompt construction.
    """

    @abstractmethod
    def build(
        self,
        contexts: Sequence[RetrievedContext],
    ) -> str:
        """
        Build a grounded context string from retrieved results.
        """
        raise NotImplementedError