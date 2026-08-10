from storage.vector_store import VectorStore


class MemoryVectorStore(VectorStore):

    def __init__(self):

        self._vectors = {}

    def save(
        self,
        document_id,
        embedding,
    ):

        self._vectors[document_id] = embedding

    def load(
        self,
        document_id,
    ):

        return self._vectors.get(document_id)

    def delete(
        self,
        document_id,
    ):

        self._vectors.pop(document_id, None)

    def exists(
        self,
        document_id,
    ):

        return document_id in self._vectors