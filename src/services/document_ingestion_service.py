from collections.abc import Sequence

from models.retrieval import DocumentChunk


class DocumentIngestionService:

    def __init__(
        self,
        chunking_strategy,
        embedding_service,
        vector_store,
        metadata_store,
    ) -> None:
        self._chunking_strategy = chunking_strategy
        self._embedding_service = embedding_service
        self._vector_store = vector_store
        self._metadata_store = metadata_store

    def ingest(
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

        chunks = self._chunking_strategy.chunk(
            document_id=document_id,
            content=content,
        )

        if not chunks:
            raise ValueError(
                "No chunks were generated from the document."
            )

        for chunk in chunks:
            embedding = self._embedding_service.embed(
                chunk.content
            )

            self._vector_store.add(
                embedding=embedding,
                metadata={
                    "document_id": chunk.document_id,
                    "chunk_id": chunk.chunk_id,
                    **dict(chunk.metadata),
                },
            )

            self._metadata_store.save(
                document_id=chunk.document_id,
                chunk_id=chunk.chunk_id,
                metadata=dict(chunk.metadata),
            )

        return chunks