# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["UploadCompleteBatchResponse"]


class UploadCompleteBatchResponse(BaseModel):
    dataset_id: str
    """Dataset ID"""

    status: str
    """Current dataset status"""
