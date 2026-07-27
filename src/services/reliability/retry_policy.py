from __future__ import annotations

import random  # used to add jitter to retry delays
import time    # used to pause execution between retry attempts

from dataclasses import dataclass
from typing import Callable
from typing import TypeVar


T = TypeVar("T")  # generic type for the operation result


@dataclass(slots=True)
class RetryConfiguration:
    """
    Configuration used by RetryPolicy.
    """

    max_attempts: int = 3  # how many times to attempt the operation
    initial_delay: float = 1.0  # initial wait time before retrying
    backoff_multiplier: float = 2.0  # factor to increase delay after each retry
    max_delay: float = 30.0  # upper limit for retry delay
    jitter: bool = True  # whether to add randomness to each delay


class RetryPolicy:
    """
    Executes operations with retry support.
    """

    def __init__(
        self,
        configuration: RetryConfiguration,
        retryable_exceptions: tuple[type[Exception], ...],
        logger,
    ):
        self._configuration = configuration  # store retry configuration
        self._retryable_exceptions = retryable_exceptions  # exception types to retry
        self._logger = logger  # logger for retry warnings

    def execute(
        self,
        operation: Callable[[], T],
    ) -> T:
        """Run the operation and retry it on configured exceptions."""

        delay = self._configuration.initial_delay  # start with the initial delay

        for attempt in range(
            1,
            self._configuration.max_attempts + 1,
        ):
            # attempt count starts at 1 and includes the final try

            try:
                return operation()  # try running the operation once

            except self._retryable_exceptions as ex:
                # only handle exceptions that are considered retryable

                if attempt == self._configuration.max_attempts:
                    raise  # re-raise after the last allowed attempt

                wait_time = min(
                    delay,
                    self._configuration.max_delay,
                )  # cap delay at the configured maximum

                if self._configuration.jitter:
                    wait_time += random.uniform(
                        0,
                        0.5,
                    )  # add a small random jitter to avoid thundering herd

                self._logger.warning(
                    "Retry %s/%s after exception: %s",
                    attempt,
                    self._configuration.max_attempts,
                    ex,
                )  # log retry attempt details

                time.sleep(wait_time)  # wait before retrying

                delay *= self._configuration.backoff_multiplier  # increase delay for next retry