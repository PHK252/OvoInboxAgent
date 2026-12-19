# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["UploadCompleteByIDResponse"]


class UploadCompleteByIDResponse(BaseModel):
    dataset_id: str
    """ID of the dataset"""

    status: str
    """Current status of the dataset after completing upload"""
