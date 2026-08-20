from collections.abc import Mapping, Sequence

from models.retrieval import RetrievedContext

from retrieval.retrieval_filter import RetrievalFilter


class MetadataFilter(RetrievalFilter):
    """
    Filters retrieved contexts using exact metadata matches.
    """

    def __init__(
        self,
        criteria: Mapping[str, object],
    ) -> None:
        if criteria is None:
            raise ValueError(
                "criteria must not be None."
            )

        self._criteria = dict(criteria)

    def apply(
        self,
        results: Sequence[RetrievedContext],
    ) -> Sequence[RetrievedContext]:

        if not results:
            return []

        if not self._criteria:
            return list(results)

        filtered_results = []

        for result in results:
            metadata = result.metadata

            if all(
                metadata.get(key) == expected_value
                for key, expected_value
                in self._criteria.items()
            ):
                filtered_results.append(result)

        return filtered_results