# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["DatasetPublishResponse"]


class DatasetPublishResponse(BaseModel):
    publish_id: str
    """Unique identifier for the publish job"""

    status: str
    """Status of the publish job"""

    message: Optional[str] = None
    """Additional information about the publish request"""
