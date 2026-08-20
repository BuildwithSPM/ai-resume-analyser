from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.retrieval import RetrievedContext


class KeywordSearchProvider(ABC):
    """
    Abstraction for keyword-based retrieval.
    """

    @abstractmethod
    def search(
        self,
        query: str,
        top_k: int,
    ) -> Sequence[RetrievedContext]:
        raise NotImplementedError