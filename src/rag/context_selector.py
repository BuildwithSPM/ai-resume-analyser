from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.retrieval import RetrievedContext


class ContextSelector(ABC):
    """
    Defines the contract for selecting retrieved contexts
    that should be provided to the language model.
    """

    @abstractmethod
    def select(
        self,
        contexts: Sequence[RetrievedContext],
        max_contexts: int,
    ) -> Sequence[RetrievedContext]:
        """
        Select the most appropriate contexts for generation.
        """
        raise NotImplementedError