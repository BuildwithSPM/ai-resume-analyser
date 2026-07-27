from dataclasses import dataclass


@dataclass(frozen=True)
class AIConfig:
    """Configuration values used when calling an AI provider."""

    provider: str  # name of the AI provider service (e.g. openai)
    model: str  # model identifier to use for generation
    temperature: float  # controls randomness in responses
    top_p: float  # nucleus sampling parameter for diversity
    max_output_tokens: int  # maximum number of tokens in generated output
    request_timeout: int  # HTTP request timeout in seconds