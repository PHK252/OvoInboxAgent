# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DatasetAugmentResponse"]


class DatasetAugmentResponse(BaseModel):
    dataset_id: Optional[str] = None
    """The augmented dataset.

    It carries this dataset’s rows plus the retrieved ones, and is ready to download
    once its status reaches `succeeded`. Null for an estimate, which creates
    nothing.
    """

    status: Optional[Literal["pending", "running", "awaiting_input", "succeeded", "failed"]] = None
    """
    Status of the augmented dataset at the moment this response was sent, in the
    same vocabulary GET /datasets/{dataset_id}/status reports. Poll that endpoint
    until it reaches `succeeded` or `failed`. An idempotent replay of a finished run
    returns its terminal status here.
    """

    domain_rows: float
    """
    Rows this run retrieves from topics matching the dataset, or the recommended
    fill an estimate priced.
    """

    general_rows: float
    """
    Rows this run retrieves from other topics, to broaden the dataset, or the
    recommended fill an estimate priced.
    """

    estimated_credits_consumed: float
    """Credits this run consumes, charged against the requested rows."""

    estimate: bool
    """Whether this was an estimate-only request (no run started)."""
