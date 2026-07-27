from __future__ import annotations  # enable future typing features

from dataclasses import dataclass  # used to define simple data containers
from typing import Callable
from typing import Generic
from typing import TypeVar

T = TypeVar("T")  # generic type for primary/fallback result


@dataclass(slots=True)
class FallbackConfiguration:
    """
    Configuration for fallback execution.
    """

    enabled: bool = True  # whether fallback behavior is enabled


class FallbackStrategy(Generic[T]):
    """
    Executes a primary operation and falls back
    to an alternative operation if needed.
    """

    def __init__(
        self,
        configuration: FallbackConfiguration,
        logger,
    ) -> None:
        self._configuration = configuration  # store fallback settings
        self._logger = logger  # logger for fallback events

    def execute(
        self,
        primary_operation: Callable[[], T],
        fallback_operation: Callable[[], T],
    ) -> T:
        """Run the primary operation and use fallback on failure."""

        try:
            return primary_operation()  # try the primary operation first

        except Exception as primary_exception:
            # if primary fails, determine whether fallback is enabled

            if not self._configuration.enabled:
                raise  # re-raise the original exception if fallback is disabled

            self._logger.warning(
                "Primary operation failed. "
                "Switching to fallback. %s",
                primary_exception,
            )  # log the failure before executing fallback

            return fallback_operation()  # run the fallback operation