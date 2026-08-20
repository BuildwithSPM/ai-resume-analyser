from collections.abc import Sequence

from models.evaluation import RetrievalEvaluationCase
from models.retrieval import RetrievedContext

from evaluation.retrieval_evaluator import RetrievalEvaluator


class PrecisionRecallEvaluator(RetrievalEvaluator):
    """
    Evaluates retrieval results using precision and recall.
    """

    def evaluate(
        self,
        evaluation_case: RetrievalEvaluationCase,
        retrieved_contexts: Sequence[RetrievedContext],
    ) -> dict[str, float]:

        expected_ids = set(
            evaluation_case.expected_document_ids
        )

        retrieved_ids = {
            context.document_id
            for context in retrieved_contexts
        }

        relevant_retrieved_ids = (
            expected_ids.intersection(
                retrieved_ids
            )
        )

        relevant_retrieved_count = len(
            relevant_retrieved_ids
        )

        precision = self._calculate_precision(
            relevant_retrieved_count,
            len(retrieved_ids),
        )

        recall = self._calculate_recall(
            relevant_retrieved_count,
            len(expected_ids),
        )

        f1_score = self._calculate_f1_score(
        precision=precision,
        recall=recall,
        )
        return {
            "precision": precision,
            "recall": recall,
            "f1_score": f1_score,
        }

    @staticmethod
    def _calculate_precision(
        relevant_retrieved_count: int,
        total_retrieved_count: int,
    ) -> float:

        if total_retrieved_count == 0:
            return 0.0

        return (
            relevant_retrieved_count
            / total_retrieved_count
        )

    @staticmethod
    def _calculate_recall(
        relevant_retrieved_count: int,
        total_expected_count: int,
    ) -> float:

        if total_expected_count == 0:
            return 0.0

        return (
            relevant_retrieved_count
            / total_expected_count
        )
    @staticmethod
    def _calculate_f1_score(
    precision: float,
    recall: float,
    ) -> float:

        if precision + recall == 0:
            return 0.0

        return (
        2 * precision * recall
        / (precision + recall)
        )