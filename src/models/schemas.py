from __future__ import annotations

from datetime import datetime, timezone
from typing import Any

from pydantic import BaseModel, Field, ConfigDict


class DocumentChunkMetadata(BaseModel):
    """
    Metadata associated with a document chunk.

    Core chunk identity and content remain explicitly modeled
    in DocumentChunk. This model contains additional contextual
    information that can vary depending on the source document.
    """

    model_config = ConfigDict(extra="allow")

    page_number: int | None = Field(
        default=None,
        ge=1,
        description="1-based page number within the source document.",
    )

    section: str | None = Field(
        default=None,
        description="Logical section from which the chunk originated.",
    )

    source_name: str | None = Field(
        default=None,
        description="Human-readable source document name.",
    )

    document_type: str | None = Field(
        default=None,
        description="Logical type of the source document.",
    )

    language: str | None = Field(
        default=None,
        description="Detected or assigned document language.",
    )

    chunking_strategy: str | None = Field(
        default=None,
        description="Strategy used to generate the chunk.",
    )

    chunk_size: int | None = Field(
        default=None,
        ge=1,
        description="Configured target chunk size.",
    )

    chunk_overlap: int | None = Field(
        default=None,
        ge=0,
        description="Configured overlap between adjacent chunks.",
    )

    additional: dict[str, Any] = Field(
        default_factory=dict,
        description="Additional source-specific metadata.",
    )


class DocumentChunk(BaseModel):
    """
    Canonical domain representation of a retrievable document chunk.
    """

    model_config = ConfigDict(extra="forbid")

    chunk_id: str = Field(
        min_length=1,
        description="Globally unique identifier for the chunk.",
    )

    document_id: str = Field(
        min_length=1,
        description="Identifier of the parent document.",
    )

    chunk_index: int = Field(
        ge=0,
        description="Zero-based position of the chunk within the document.",
    )

    text: str = Field(
        min_length=1,
        description="Normalized textual content of the chunk.",
    )

    content_hash: str = Field(
        min_length=1,
        description="Stable hash representing the chunk content.",
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        description="UTC timestamp when the chunk model was created.",
    )

    metadata: DocumentChunkMetadata = Field(
        default_factory=DocumentChunkMetadata,
        description="Additional contextual metadata for the chunk.",
    )