import time

from openai import APITimeoutError
from openai import APIConnectionError
from openai import RateLimitError

from services.openai_service import OpenAIService
from services.cache_service import CacheService
from parser.response_parser import ResponseParser
from services.reliability import circuit_breaker
from services.reliability.fallback import FallbackStrategy
from services.reliability.fallback import FallbackStrategy
from services.reliability.retry_policy import RetryPolicy
from services.reliability.timeout import TimeoutExecutor
from services.reliability.timeout import TimeoutExecutor
from utils.logger import logger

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
        self.retry_policy = RetryPolicy()
        self.TimeoutExecutor = TimeoutExecutor()
        self.circuit_breaker = circuit_breaker()
        self.FallbackStrategy = FallbackStrategy()




    def generate(self, prompt):
        cached_response = self.cache_service.load(prompt)
        if cached_response is not None:
            logger.info("Cache hit.")
            return cached_response
        
        retries = 0
        backoff = INITIAL_BACKOFF_SECONDS
        
        for attempt in range(MAX_RETRIES + 1):
            try:
                logger.info(
                    "Calling OpenAI (attempt %s).",
                    attempt,
                )
                response = self.service.analyze_resume(prompt)
                result_text = self.parser.extract_text(response)
                self.cache_service.save(prompt, result_text)
                logger.info("OpenAI request succeeded.")
                return result_text

            except self.RETRYABLE_EXCEPTIONS as ex:
                

                if (
                    not ENABLE_RETRY
                    or retries > MAX_RETRIES
                ):
                    logger.exception(
                        "Retry limit exceeded."
                    )
                    raise

                logger.warning(
                    "Transient failure (%s). "
                    "Retrying in %.1f seconds...",
                    type(ex).__name__,
                    backoff,
                )

                time.sleep(backoff)
                backoff *= 2