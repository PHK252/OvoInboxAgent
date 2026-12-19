# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["Dataset", "ConfiguredColumnMapping", "EvaluationSummary", "Progress", "ErrorData"]


class ConfiguredColumnMapping(BaseModel):
    """User-configured column mapping. Null if not yet configured."""

    prompt: Optional[str] = None

    completion: Optional[str] = None

    chat: Optional[str] = None

    context: List[str]

    image: Optional[str] = None


class EvaluationSummary(BaseModel):
    """Compact evaluation summary. Null if evaluation has not completed."""

    grade_before: Optional[str] = None
    """Letter grade (A-E) before adaptation"""

    grade_after: Optional[str] = None
    """Letter grade (A-E) after adaptation"""

    score_before: Optional[float] = None
    """Quality score before adaptation"""

    score_after: Optional[float] = None
    """Quality score after adaptation"""

    improvement_percent: Optional[float] = None
    """Relative improvement percentage"""


class Progress(BaseModel):
    """Processing progress. Null when no run is active."""

    percent: Optional[int] = None
    """Progress percentage (0-100)"""

    processed_rows: Optional[int] = None
    """Number of rows processed so far"""

    total_rows: Optional[int] = None
    """Total rows to process (samples_to_process or row_count)"""


class ErrorData(BaseModel):
    """Error details if the dataset failed. Null otherwise."""

    message: Optional[str] = None
    """Error message"""

    code: Optional[str] = None
    """Stable error code when the failure was structured (e.g. E0100)"""

    level: Optional[Literal["error", "warning"]] = None
    """Severity when known"""


class Dataset(BaseModel):
    dataset_id: str
    """Unique dataset identifier"""

    kind: Optional[
        Literal["uploaded", "combined", "invented", "augmented", "translated", "localized", "extended", "adapted"]
    ] = None
    """How this dataset came about.

    `uploaded` was supplied by you, `combined` merges several datasets, `invented`
    was generated from a prompt, `augmented` adds rows retrieved from the curated
    pool to another dataset, `translated` / `localized` add translated copies of
    another dataset’s rows, `extended` adds a next user turn to each of another
    dataset’s conversations, and `adapted` is one adapt run of an uploaded or
    invented dataset, returned only when you request that run’s id directly.
    """

    source_dataset_id: Optional[str] = None
    """The dataset this one was derived from.

    Set when `kind` is `augmented`, `translated`, `localized`, `extended` or
    `adapted` (the dataset that was adapted). Null for `uploaded` and `invented`,
    and for `combined`, which has several sources rather than one.
    """

    name: Optional[str] = None
    """Human-readable name for the dataset"""

    status: Literal["pending", "running", "succeeded", "failed"]
    """Lifecycle status: pending, running, succeeded, or failed"""

    created_at: datetime
    """Timestamp when the dataset was created"""

    created_by_user_id: Optional[str] = None
    """User who created the dataset"""

    updated_at: datetime
    """Timestamp of the last update"""

    row_count: Optional[int] = None
    """Total number of rows in the dataset"""

    configured_column_mapping: Optional[ConfiguredColumnMapping] = None
    """User-configured column mapping. Null if not yet configured."""

    evaluation_summary: Optional[EvaluationSummary] = None
    """Compact evaluation summary. Null if evaluation has not completed."""

    run_id: Optional[str] = None
    """ID of the currently active run"""

    progress: Optional[Progress] = None
    """Processing progress. Null when no run is active."""

    error_data: Optional[ErrorData] = None
    """Error details if the dataset failed. Null otherwise."""

    image_column_formats: Optional[Dict[str, Literal["embedded_bytes", "url", "file_reference"]]] = None
    """Per-column export encoding for detected image columns (column name → format).

    Use with `GET /datasets/{dataset_id}/download`: look up the active image column
    (mapped image column that is also in `configured_column_mapping.context`) to
    determine how each row's `original_image` is encoded. Null or empty when no
    image columns were detected.
    """
