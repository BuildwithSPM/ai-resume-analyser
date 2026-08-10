from collections.abc import Sequence

from models.retrieval import DocumentChunk
from retrieval.chunking_strategy import ChunkingStrategy


class FixedSizeChunkingStrategy(ChunkingStrategy):
    """
    Splits documents into fixed-size character windows
    with configurable overlap.
    """

    def __init__(
        self,
        chunk_size: int,
        overlap: int,
    ) -> None:

        if chunk_size <= 0:
            raise ValueError(
                "chunk_size must be greater than zero."
            )

        if overlap < 0:
            raise ValueError(
                "overlap cannot be negative."
            )

        if overlap >= chunk_size:
            raise ValueError(
                "overlap must be smaller than chunk_size."
            )

        self._chunk_size = chunk_size
        self._overlap = overlap

    def chunk(
        self,
        document_id: str,
        content: str,
    ) -> Sequence[DocumentChunk]:

        if not document_id or not document_id.strip():
            raise ValueError(
                "document_id must not be empty."
            )

        if not content or not content.strip():
            raise ValueError(
                "Document content must not be empty."
            )

        content = content.strip()

        chunks: list[DocumentChunk] = []

        start = 0
        chunk_number = 1

        step = self._chunk_size - self._overlap

        while start < len(content):

            end = min(
                start + self._chunk_size,
                len(content),
            )

            chunk_content = content[start:end].strip()

            if chunk_content:
                chunk_id = (
                    f"{document_id}"
                    f"-chunk-{chunk_number:04d}"
                )

                chunks.append(
                    DocumentChunk(
                        document_id=document_id,
                        chunk_id=chunk_id,
                        content=chunk_content,
                        metadata={
                            "chunk_number": chunk_number,
                            "chunk_size": len(chunk_content),
                        },
                    )
                )

                chunk_number += 1

            start += step

        return chunks