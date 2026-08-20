class GroundedPromptBuilder:
    """
    Builds prompts that instruct the language model to answer
    using only retrieved context.
    """

    def build(
        self,
        query: str,
        context: str,
    ) -> str:

        if not query or not query.strip():
            raise ValueError(
                "query must not be empty."
            )

        instructions = (
            "Answer the user's question using only the "
            "provided context.\n"
            "Do not invent information.\n"
            "Do not assume facts that are not present "
            "in the context.\n"
            "If the answer cannot be determined from "
            "the context, clearly say so.\n"
        )

        return (
            f"{instructions}\n"
            f"CONTEXT:\n"
            f"{context}\n\n"
            f"QUESTION:\n"
            f"{query}\n\n"
            "ANSWER:"
        )