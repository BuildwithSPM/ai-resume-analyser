from __future__ import annotations  # allow future typing features

from dataclasses import dataclass  # used to define simple configuration containers
from enum import Enum  # used for circuit breaker states
from time import monotonic  # monotonic clock for timeout calculations
from typing import Callable
from typing import TypeVar

T = TypeVar("T")  # generic result type for operations


class CircuitState(Enum):
    CLOSED = "closed"  # normal operation state
    OPEN = "open"  # stop calling the operation after repeated failures
    HALF_OPEN = "half_open"  # test the operation again after timeout


@dataclass(slots=True)
class CircuitBreakerConfiguration:
    failure_threshold: int = 5  # failures before opening the circuit
    recovery_timeout_seconds: float = 30.0  # wait time before retrying after open


class CircuitBreaker:

    def __init__(
        self,
        configuration: CircuitBreakerConfiguration,
        logger,
    ) -> None:
        self._configuration = configuration  # configuration object for thresholds and timeout
        self._logger = logger  # logger used for state transition messages

        self._state = CircuitState.CLOSED  # start in closed state
        self._failure_count = 0  # consecutive failure counter
        self._opened_at: float | None = None  # timestamp when circuit opened

    def execute(
        self,
        operation: Callable[[], T],
    ) -> T:
        """Execute the operation, enforcing circuit breaker state."""

        self._transition_if_ready()  # move to HALF_OPEN when timeout passes

        if self._state == CircuitState.OPEN:
            raise RuntimeError(
                "Circuit breaker is OPEN."
            )  # reject calls while circuit remains open

        try:
            result = operation()  # perform the operation
            self._on_success()  # reset state after success
            return result

        except Exception:
            self._on_failure()  # update failure counters and transition state
            raise

    def _transition_if_ready(self) -> None:
        """Move from OPEN to HALF_OPEN if recovery timeout has elapsed."""

        if self._state != CircuitState.OPEN:
            return  # nothing to do unless circuit is open

        assert self._opened_at is not None

        elapsed = monotonic() - self._opened_at  # elapsed time since open

        if (
            elapsed
            >= self._configuration.recovery_timeout_seconds
        ):
            self._logger.info(
                "Circuit entering HALF_OPEN state."
            )
            self._state = CircuitState.HALF_OPEN  # allow one test call

    def _on_success(self) -> None:
        """Reset circuit state after a successful operation."""

        if self._state == CircuitState.HALF_OPEN:
            self._logger.info(
                "Circuit CLOSED after successful recovery."
            )  # successful recovery from open state

        self._failure_count = 0  # clear failure count
        self._opened_at = None  # clear the open timestamp
        self._state = CircuitState.CLOSED  # return to normal operation

    def _on_failure(self) -> None:
        """Record a failure and open the circuit if the threshold is reached."""

        self._failure_count += 1  # increment failure count

        if (
            self._failure_count
            >= self._configuration.failure_threshold
        ):
            self._state = CircuitState.OPEN  # trip the circuit
            self._opened_at = monotonic()  # record when it opened

            self._logger.error(
                "Circuit OPEN after %s failures.",
                self._failure_count,
            )  # log the open state transition