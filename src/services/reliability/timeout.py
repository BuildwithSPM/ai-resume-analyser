from __future__ import annotations  # enable future Python typing features

from dataclasses import dataclass  # used to define simple data containers
from concurrent.futures import ThreadPoolExecutor  # executes operations in a worker thread
from concurrent.futures import TimeoutError  # raised when a future exceeds a timeout
from typing import Callable
from typing import TypeVar

T = TypeVar("T")  # generic result type for operations


@dataclass(slots=True)
class TimeoutConfiguration:
    """
    Configuration for operation timeout.
    """

    timeout_seconds: float = 30.0  # maximum allowed execution time in seconds


class TimeoutExecutor:
    """
    Executes operations with a maximum execution time.
    """

    def __init__(
        self,
        configuration: TimeoutConfiguration,
        logger,
    ) -> None:
        self._configuration = configuration  # store timeout settings
        self._logger = logger  # logger for errors and diagnostics

    def execute(
        self,
        operation: Callable[[], T],
    ) -> T:
        """Execute the provided operation and enforce the configured timeout."""

        with ThreadPoolExecutor(max_workers=1) as executor:
            # create a worker thread to run the operation

            future = executor.submit(operation)
            # submit the operation for execution and get a Future

            try:
                return future.result(
                    timeout=self._configuration.timeout_seconds
                )
                # wait for the operation result, raising TimeoutError if it takes too long

            except TimeoutError:
                # handle timeout separately from normal operation exceptions

                self._logger.error(
                    "Operation exceeded timeout of %.2f seconds.",
                    self._configuration.timeout_seconds,
                )
                # log the timeout event with the configured duration

                future.cancel()
                # cancel the future if it is still running

                raise TimeoutError(
                    f"Operation exceeded "
                    f"{self._configuration.timeout_seconds} seconds."
                )
                # raise a clear timeout exception message