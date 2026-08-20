from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.retrieval import RetrievedContext


class VectorSearchProvider(ABC):
    """
    Abstraction for nearest-neighbor vector retrieval.
    """

    @abstractmethod
    def search(
        self,
        query_embedding: Sequence[float],
        top_k: int,
    ) -> Sequence[RetrievedContext]:
        """
        Return the most relevant contexts for a query embedding.
        """
        raise NotImplementedError