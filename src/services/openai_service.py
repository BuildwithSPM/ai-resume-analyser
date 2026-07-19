from openai import OpenAI

from src.config.settings import MODEL_NAME
from src.utils.logger import logger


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
                model=MODEL_NAME,
                input=prompt
            )

            logger.info("Response received")

            return response

        except Exception:
            logger.exception("OpenAI request failed")
            raise