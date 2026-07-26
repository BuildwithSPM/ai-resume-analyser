import time

from openai import APITimeoutError
from openai import APIConnectionError
from openai import RateLimitError

from services.openai_service import OpenAIService
from services.cache_service import CacheService
from config.reliability import (
    ENABLE_RETRY,
    INITIAL_BACKOFF_SECONDS,
    MAX_RETRIES,
)


class ReliableOpenAIService:
    def __init__(self):
        self.service = OpenAIService()
        self.cache_service = CacheService()

    def generate(self, prompt):
        chached_response = self.cache_service.load(prompt)
        if chached_response is not None:
            return chached_response
        
        retries = 0
        backoff = INITIAL_BACKOFF_SECONDS

        while True:
            try:
                response = self.service.analyze_resume(prompt)
                self.cache_service.save(prompt, response)
                return response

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