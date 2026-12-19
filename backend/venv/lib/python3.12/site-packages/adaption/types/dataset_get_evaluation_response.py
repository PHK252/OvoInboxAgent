# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Optional

from .._models import BaseModel

__all__ = ["DatasetGetEvaluationResponse", "Quality"]


class Quality(BaseModel):
    """Structured quality metrics. Null until evaluation completes."""

    grade_before: Optional[str] = None
    """Letter grade (A-E) before adaptation"""

    grade_after: Optional[str] = None
    """Letter grade (A-E) after adaptation"""

    score_before: Optional[float] = None
    """Quality score (0-10) before adaptation"""

    score_after: Optional[float] = None
    """Quality score (0-10) after adaptation"""

    percentile_after: Optional[float] = None
    """Percentile rank (0-100) after adaptation"""

    improvement_percent: Optional[float] = None
    """Relative quality improvement as a percentage"""


class DatasetGetEvaluationResponse(BaseModel):
    dataset_id: str
    """Dataset ID"""

    status: Optional[str] = None
    """Evaluation pipeline status: pending | running | succeeded | failed | skipped"""

    quality: Optional[Quality] = None
    """Structured quality metrics. Null until evaluation completes."""

    raw_results: Optional[Dict[str, object]] = None
    """Raw evaluation results payload for advanced use.

    Null until evaluation completes.
    """
