class Retriever:

    def __init__(
        self,
        embedding_service,
        vector_store,
        similarity_engine,
        ranking_service,
        retrieval_filter=None,
    ):
        # store collaborators used for retrieval
        self.embedding_service = embedding_service
        self.vector_store = vector_store
        self.similarity_engine = similarity_engine
        self.ranking_service = ranking_service
        self.retrieval_filter = retrieval_filter

    def retrieve(self, query: str, top_k: int):
        """Retrieve the top-k relevant contexts for the given query.

        This base implementation raises NotImplementedError and should be
        implemented by concrete retriever classes.
        """
        raise NotImplementedError()