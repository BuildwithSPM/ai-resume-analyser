from dataclasses import dataclass
from collections.abc import Sequence


@dataclass(frozen=True)
class RetrievalEvaluationCase:
    """
    Represents a retrieval evaluation case containing
    a query and the document identifiers expected to
    be relevant for that query.
    """

    query: str
    expected_document_ids: Sequence[str]