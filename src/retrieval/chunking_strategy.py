from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.retrieval import DocumentChunk


class ChunkingStrategy(ABC):
    """
    Strategy abstraction for converting a document
    into searchable chunks.
    """

    @abstractmethod
    def chunk(
        self,
        document_id: str,
        content: str,
    ) -> Sequence[DocumentChunk]:
        """
        Split document content into logical chunks.
        """
        raise NotImplementedError