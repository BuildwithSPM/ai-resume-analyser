from dataclasses import dataclass
from typing import Sequence

from rag.prompt_builder import RAGPromptBuilder
from rag.retriever import Retriever
from services.openai_service import OpenAIService
from models.retrieval import RetrievedContext


@dataclass(frozen=True)
class RAGResponse:
    answer: str
    contexts: Sequence[RetrievedContext]


class RAGService:
    """Application service coordinating the RAG workflow."""

    def __init__(
        self,
        retriever: Retriever,
        prompt_builder: RAGPromptBuilder,
        openai_service: OpenAIService,
    ) -> None:
        self._retriever = retriever
        self._prompt_builder = prompt_builder
        self._openai_service = openai_service

    def answer(
        self,
        query: str,
        top_k: int = 5,
    ) -> RAGResponse:

        if not query or not query.strip():
            raise ValueError("Query must not be empty.")

        if top_k <= 0:
            raise ValueError("top_k must be greater than zero.")

        contexts = self._retriever.retrieve(
            query=query.strip(),
            top_k=top_k,
        )

        prompt = self._prompt_builder.build(
            query=query,
            contexts=contexts,
        )

        answer = self._openai_service.generate(
            prompt=prompt,
        )

        return RAGResponse(
            answer=answer,
            contexts=contexts,
        )