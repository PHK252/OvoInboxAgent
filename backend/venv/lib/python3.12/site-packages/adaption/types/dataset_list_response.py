# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["DatasetListResponse"]


class DatasetListResponse(BaseModel):
    dataset_id: str
    """Dataset ID"""

    name: Optional[str] = None
    """Dataset name"""

    status: Literal["pending", "running", "awaiting_input", "succeeded", "failed"]
    """Dataset status"""

    updated_at: datetime
    """Last updated timestamp"""

    created_at: datetime
    """Timestamp when the dataset was created"""

    row_count: Optional[int] = None
    """Total number of rows"""

    description: Optional[str] = None
    """Auto-generated description of the dataset contents"""
