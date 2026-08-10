from abc import ABC
from abc import abstractmethod


class VectorStore(ABC):

    @abstractmethod
    def save(
        self,
        document_id: str,
        embedding: list[float]
    ):
        ...

    @abstractmethod
    def load(
        self,
        document_id: str
    ) -> list[float] | None:
        ...

    @abstractmethod
    def delete(
        self,
        document_id: str
    ):
        ...

    @abstractmethod
    def exists(
        self,
        document_id: str
    ) -> bool:
        ...