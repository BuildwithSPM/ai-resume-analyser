from src.models.retrieval import RetrievedContext
from retrieval.metadata_filter import MetadataFilter


def test_metadata_filter_keeps_matching_results():

    results = [
        RetrievedContext(
            content="Python developer",
            score=0.91,
            metadata={
                "country": "India",
            },
        ),
        RetrievedContext(
            content="Java developer",
            score=0.88,
            metadata={
                "country": "USA",
            },
        ),
    ]

    filter_ = MetadataFilter(
        {
            "country": "India",
        }
    )

    filtered = filter_.apply(results)

    assert len(filtered) == 1
    assert filtered[0].metadata["country"] == "India"