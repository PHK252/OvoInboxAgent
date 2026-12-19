# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["CustomEval"]


class CustomEval(BaseModel):
    custom_eval_id: str

    dataset_id: str

    status: str
    """pending | running | succeeded | failed"""

    judge_prompt: str

    name: Optional[str] = None

    score_before: Optional[float] = None
    """Mean rubric score on the original pairs. Null until the eval succeeds."""

    score_after: Optional[float] = None
    """Mean rubric score on the adapted pairs. Null until the eval succeeds."""

    improvement_percent: Optional[float] = None
    """Percentage change from score_before to score_after.

    Null until the eval succeeds.
    """

    scored_rows: Optional[int] = None
    """Rows the judge scored.

    A rubric score is an average over this sample, not the whole dataset.
    """

    error_message: Optional[str] = None

    created_at: datetime

    completed_at: Optional[datetime] = None
