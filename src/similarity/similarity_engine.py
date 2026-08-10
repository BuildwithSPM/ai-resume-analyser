from abc import ABC
from abc import abstractmethod


class SimilarityEngine(ABC):

    @abstractmethod
    def similarity(
        self,
        vector_a: list[float],
        vector_b: list[float],
    ) -> float:
        ...