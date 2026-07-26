import time

from openai import APITimeoutError
from openai import APIConnectionError
from openai import RateLimitError

from services.openai_service import OpenAIService
from config.reliability import (
    ENABLE_RETRY,
    INITIAL_BACKOFF_SECONDS,
    MAX_RETRIES,
)


class ReliableOpenAIService:
    def __init__(self):
        self.service = OpenAIService()

    def generate(self, prompt):
        retries = 0
        backoff = INITIAL_BACKOFF_SECONDS

        while True:
            try:
                return self.service.generate(prompt)

            except (
                APITimeoutError,
                APIConnectionError,
                RateLimitError,
            ):
                retries += 1

                if (
                    not ENABLE_RETRY
                    or retries > MAX_RETRIES
                ):
                    raise

                time.sleep(backoff)
                backoff *= 2