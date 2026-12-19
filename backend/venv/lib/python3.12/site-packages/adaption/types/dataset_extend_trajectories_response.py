# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["DatasetExtendTrajectoriesResponse"]


class DatasetExtendTrajectoriesResponse(BaseModel):
    run_id: Optional[str] = None
    """Unique identifier for this pipeline run. Null for estimate-only requests."""

    dataset_id: Optional[str] = None
    """The dataset the run writes to.

    Poll GET /datasets/{dataset_id}/status and download from GET
    /datasets/{dataset_id}/download with this id. Null for estimate-only requests.
    """

    estimated_minutes: float = FieldInfo(alias="estimatedMinutes")
    """Estimated processing time in minutes"""

    estimated_credits_consumed: float = FieldInfo(alias="estimatedCreditsConsumed")
    """Estimated number of credits that will be consumed by this run"""

    estimate: bool
    """Whether this was an estimate-only request (no run started)"""

    multimodal_pricing_applied: bool = FieldInfo(alias="multimodalPricingApplied")
    """
    True when an image column is mapped and also listed in context_columns; each
    output row is billed at a higher rate.
    """

    credit_multiplier: Optional[float] = FieldInfo(alias="creditMultiplier", default=None)
    """10 credits per 100 output rows when multimodalPricingApplied is true.

    Omitted for text-only pricing.
    """
