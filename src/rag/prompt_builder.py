from collections.abc import Sequence

from models.retrieval import RetrievedContext


class RAGPromptBuilder:
    """Builds grounded prompts from retrieved context."""

    SYSTEM_INSTRUCTIONS = (
        "You are an enterprise AI assistant. "
        "Answer the user's question using only the supplied context. "
        "Do not invent facts or introduce unsupported information. "
        "If the answer cannot be determined from the supplied context, "
        "clearly state that the information is not available."
    )

    def build(
        self,
        query: str,
        contexts: Sequence[RetrievedContext],
    ) -> str:
        if not query or not query.strip():
            raise ValueError("Query must not be empty.")

        context_text = self._build_context(contexts)

        return (
            f"{self.SYSTEM_INSTRUCTIONS}\n\n"
            f"Retrieved Context:\n"
            f"{context_text}\n\n"
            f"User Question:\n"
            f"{query.strip()}"
        )

    @staticmethod
    def _build_context(
        contexts: Sequence[RetrievedContext],
    ) -> str:
        if not contexts:
            return "No relevant context was retrieved."

        sections = []

        for index, context in enumerate(contexts, start=1):
            sections.append(
                f"[Source {index}]\n"
                f"{context.content}"
            )

        return "\n\n".join(sections)