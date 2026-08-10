from openai import OpenAI

from config.settings import ai
from utils.logger import logger


class OpenAIService:
    """
    Handles all communication with OpenAI.
    """

    def __init__(self):
        self.client = OpenAI()

    def analyze_resume(self, prompt: str):

        try:
            logger.info("Sending request to OpenAI")

            response = self.client.responses.create(
                model=ai.model,
                temperature=ai.temperature,
                top_p=ai.top_p,
                max_output_tokens=ai.max_output_tokens,
                input=prompt
            )

            logger.info("Response received")

            return response

        except Exception:
            logger.exception("OpenAI request failed")
            raise