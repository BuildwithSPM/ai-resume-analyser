from dataclasses import dataclass
from collections.abc import Sequence

from models.retrieval import RetrievedContext


@dataclass(frozen=True)
class RAGResponse:
    """
    Represents a grounded response together with
    the contexts used as supporting evidence.
    """

    answer: str
    sources: Sequence[RetrievedContext]