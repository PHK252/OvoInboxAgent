from __future__ import annotations

import time
from typing import Type, TypeVar, Callable, Optional, Awaitable, AbstractSet
from typing_extensions import Protocol

from adaption._exceptions import APIStatusError

TERMINAL_STATUSES = frozenset({"succeeded", "failed"})
# A dataset at `awaiting_input` will not move until the caller acts.
DATASET_TERMINAL_STATUSES = frozenset({"succeeded", "failed", "awaiting_input"})
# Training runs and jobs can also be cancelled, which datasets cannot.
TRAINING_TERMINAL_STATUSES = frozenset({"succeeded", "failed", "cancelled"})
# Dataset evaluation is skipped for datasets that never reach the quality pipeline.
EVALUATION_TERMINAL_STATUSES = frozenset({"succeeded", "failed", "skipped"})
TRANSIENT_STATUS_CODES = frozenset({502, 503, 504})

# Training is far slower than dataset adaptation — a single AutoScientist iteration
# is a full train-and-evaluate cycle — so it polls less often and waits longer.
TRAINING_INITIAL_INTERVAL = 10.0
TRAINING_MAX_INTERVAL = 60.0
TRAINING_TIMEOUT = 14400.0  # 4 hours


class _HasStatus(Protocol):
    # Optional because the evaluation response reports `None` before the pipeline starts.
    @property
    def status(self) -> Optional[str]: ...


_StatusT = TypeVar("_StatusT", bound=_HasStatus)


class PollTimeout(TimeoutError):
    """Raised when polling for completion exceeds the timeout."""

    noun = "Resource"

    def __init__(self, resource_id: str, timeout: float, last_status: str) -> None:
        self.resource_id = resource_id
        self.timeout = timeout
        self.last_status = last_status
        super().__init__(f"{self.noun} {resource_id} did not complete within {timeout}s (last status: {last_status})")


class DatasetTimeout(PollTimeout):
    """Raised when polling for dataset completion exceeds the timeout."""

    noun = "Dataset"

    @property
    def dataset_id(self) -> str:
        return self.resource_id


class TrainingTimeout(PollTimeout):
    """Raised when polling for a training job or AutoScientist run exceeds the timeout.

    The run itself keeps going server-side; poll again or call `get` to resume tracking.
    """

    noun = "Training run"


def poll_until_terminal(
    get_status: Callable[[str], _StatusT],
    resource_id: str,
    *,
    initial_interval: float = 2.0,
    max_interval: float = 30.0,
    backoff_factor: float = 2.0,
    timeout: float = 3600.0,
    terminal_statuses: AbstractSet[str] = TERMINAL_STATUSES,
    timeout_error: Type[PollTimeout] = DatasetTimeout,
) -> _StatusT:
    """Poll using a callable until terminal status."""
    interval = initial_interval
    start = time.monotonic()

    while True:
        try:
            status = get_status(resource_id)
        except APIStatusError as e:
            if e.status_code in TRANSIENT_STATUS_CODES:
                elapsed = time.monotonic() - start
                if elapsed >= timeout:
                    raise timeout_error(resource_id, timeout, "unknown (transient error)") from e
                time.sleep(interval)
                interval = min(interval * backoff_factor, max_interval)
                continue
            raise

        if status.status in terminal_statuses:
            return status

        elapsed = time.monotonic() - start
        if elapsed >= timeout:
            raise timeout_error(resource_id, timeout, status.status or "unknown")

        time.sleep(interval)
        interval = min(interval * backoff_factor, max_interval)


async def async_poll_until_terminal(
    get_status: Callable[[str], Awaitable[_StatusT]],
    resource_id: str,
    *,
    initial_interval: float = 2.0,
    max_interval: float = 30.0,
    backoff_factor: float = 2.0,
    timeout: float = 3600.0,
    terminal_statuses: AbstractSet[str] = TERMINAL_STATUSES,
    timeout_error: Type[PollTimeout] = DatasetTimeout,
) -> _StatusT:
    """Async version of poll_until_terminal."""
    import asyncio

    interval = initial_interval
    start = time.monotonic()

    while True:
        try:
            status = await get_status(resource_id)
        except APIStatusError as e:
            if e.status_code in TRANSIENT_STATUS_CODES:
                elapsed = time.monotonic() - start
                if elapsed >= timeout:
                    raise timeout_error(resource_id, timeout, "unknown (transient error)") from e
                await asyncio.sleep(interval)
                interval = min(interval * backoff_factor, max_interval)
                continue
            raise

        if status.status in terminal_statuses:
            return status

        elapsed = time.monotonic() - start
        if elapsed >= timeout:
            raise timeout_error(resource_id, timeout, status.status or "unknown")

        await asyncio.sleep(interval)
        interval = min(interval * backoff_factor, max_interval)
