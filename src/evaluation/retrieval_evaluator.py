from abc import ABC, abstractmethod
from collections.abc import Sequence

from models.evaluation import RetrievalEvaluationCase
from models.retrieval import RetrievedContext


class RetrievalEvaluator(ABC):
    """
    Defines the contract for evaluating retrieval quality.
    """

    @abstractmethod
    def evaluate(
        self,
        evaluation_case: RetrievalEvaluationCase,
        retrieved_contexts: Sequence[RetrievedContext],
    ) -> dict[str, float]:
        """
        Evaluate retrieved contexts against expected
        relevant documents.
        """
        raise NotImplementedError