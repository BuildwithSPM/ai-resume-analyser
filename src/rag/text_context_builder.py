from collections.abc import Sequence

from models.retrieval import RetrievedContext

from rag.context_builder import ContextBuilder


class TextContextBuilder(ContextBuilder):
    """
    Builds a structured textual representation of
    retrieved contexts for use in prompts.
    """

    def build(
        self,
        contexts: Sequence[RetrievedContext],
    ) -> str:

        if not contexts:
            return ""

        sections = []

        for index, context in enumerate(
            contexts,
            start=1,
        ):
            sections.append(
                f"[SOURCE {index}]\n"
                f"{context.content}"
            )

        return "\n\n".join(sections)