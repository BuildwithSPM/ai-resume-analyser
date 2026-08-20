from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.retrieval import RetrievedContext


class RetrievalFilter(ABC):
    """
    Defines the contract for filtering retrieved contexts.
    """

    @abstractmethod
    def apply(
        self,
        results: Sequence[RetrievedContext],
    ) -> Sequence[RetrievedContext]:
        """
        Return only contexts that satisfy the filter criteria.
        """
        raise NotImplementedError