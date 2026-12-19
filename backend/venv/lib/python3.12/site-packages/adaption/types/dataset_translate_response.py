# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DatasetTranslateResponse"]


class DatasetTranslateResponse(BaseModel):
    dataset_id: Optional[str] = None
    """The expanded dataset.

    It carries this dataset’s rows plus the new ones, and is ready to download once
    its status reaches `succeeded`. Null for an estimate, which creates nothing.
    """

    status: Optional[Literal["pending", "running", "awaiting_input", "succeeded", "failed"]] = None
    """
    Status of the expanded dataset at the moment this response was sent, in the same
    vocabulary GET /datasets/{dataset_id}/status reports. Poll that endpoint until
    it reaches `succeeded` or `failed`. An idempotent replay of a finished run
    returns its terminal status here.
    """

    estimated_credits_consumed: float
    """Credits this run consumes, charged against the rows it adds.

    Zero on an idempotent replay: the earlier run reserved the credits, and this
    call charges nothing.
    """

    estimate: bool
    """Whether this was an estimate-only request (no run started)."""

    estimated_new_rows: float
    """Rows this run adds, which is what the credit cost is charged against.

    Zero on an idempotent replay, which adds none.
    """
