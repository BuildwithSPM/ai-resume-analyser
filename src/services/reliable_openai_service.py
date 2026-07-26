import time

from openai import APITimeoutError
from openai import APIConnectionError
from openai import RateLimitError

from services.openai_service import OpenAIService
from services.cache_service import CacheService
from parser.response_parser import ResponseParser
from config.reliability import (
    ENABLE_RETRY,
    INITIAL_BACKOFF_SECONDS,
    MAX_RETRIES,
)


class ReliableOpenAIService:
    def __init__(self):
        self.service = OpenAIService()
        self.cache_service = CacheService()
        self.parser = ResponseParser()

    def generate(self, prompt):
        cached_response = self.cache_service.load(prompt)
        if cached_response is not None:
            return cached_response
        
        retries = 0
        backoff = INITIAL_BACKOFF_SECONDS

        while True:
            try:
                response = self.service.analyze_resume(prompt)
                result_text = self.parser.extract_text(response)
                self.cache_service.save(prompt, result_text)
                return result_text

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