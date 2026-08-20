from dataclasses import dataclass
from typing import Any, Mapping


@dataclass(frozen=True)
class DocumentChunk:
    """
    Represents a logical searchable chunk of a source document.
    """

    document_id: str
    chunk_id: str
    content: str
    metadata: Mapping[str, Any]

@dataclass(frozen=True)
class RetrievalResult:
    content: str
    score: float
    metadata: Mapping[str, Any]