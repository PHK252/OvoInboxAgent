# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DatasetGetStatusResponse", "Progress", "ErrorData"]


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


class DatasetGetStatusResponse(BaseModel):
    dataset_id: str
    """Dataset ID"""

    status: Literal["pending", "running", "awaiting_input", "succeeded", "failed"]
    """Current processing status.

    `awaiting_input` means the dataset is uploaded but waiting for you to start
    adaptation via datasets.adapt(column_mapping=...) — it will not progress on its
    own. An uploaded document dataset with no `row_count` yet is instead waiting for
    POST /datasets/{dataset_id}/launch-preprocessing.
    """

    row_count: Optional[int] = None
    """Number of rows in the dataset"""

    progress: Optional[Progress] = None
    """Processing progress. Null when no run is active."""

    error_data: Optional[ErrorData] = None
    """Error details if the dataset failed. Null otherwise."""
