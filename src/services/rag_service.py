from dataclasses import dataclass
from typing import Sequence

from rag.prompt_builder import RAGPromptBuilder
from rag.retriever import Retriever
from services.openai_service import OpenAIService
from models.retrieval import RetrievedContext

from rag.context_builder import ContextBuilder
from rag.context_selector import ContextSelector
from rag.grounded_prompt_builder import (
    GroundedPromptBuilder,
)
from retrieval.hybrid_retriever import HybridRetriever


@dataclass(frozen=True)
class RAGResponse:
    answer: str
    contexts: Sequence[RetrievedContext]


class RAGService:
    """Application service coordinating the RAG workflow."""

    def __init__(
        self,
        #retriever: Retriever,
        #prompt_builder: RAGPromptBuilder,
        openai_service: OpenAIService,
        retriever: HybridRetriever,
        context_selector: ContextSelector,
        context_builder: ContextBuilder,
        prompt_builder: GroundedPromptBuilder,
    ) -> None:
        self._retriever = retriever
        self._prompt_builder = prompt_builder
        self._context_selector = context_selector
        self._context_builder = context_builder
        self._openai_service = openai_service

    def answer(
        self,
        query: str,
        candidate_k: int,
        final_k: int,
        max_contexts: int,
    ) -> str:

        retrieved_contexts = (
            self._retriever.retrieve(
                query=query,
                candidate_k=candidate_k,
                final_k=final_k,
            )
        )

        selected_contexts = (
            self._context_selector.select(
                contexts=retrieved_contexts,
                max_contexts=max_contexts,
            )
        )

        context_text = (
            self._context_builder.build(
                contexts=selected_contexts,
            )
        )

        prompt = self._prompt_builder.build(
            query=query,
            context=context_text,
        )

        return self._openai_service.generate(
            prompt
        )