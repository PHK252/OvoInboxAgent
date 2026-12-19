# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["DatasetLaunchPreprocessingResponse"]


class DatasetLaunchPreprocessingResponse(BaseModel):
    dataset_id: str
    """ID of the dataset"""

    status: str
    """Dataset status after the launch.

    Poll GET /datasets/{dataset_id}/status until it reports `awaiting_input`, then
    call POST /datasets/{dataset_id}/adapt.
    """

    credits_escrowed: Optional[float] = None
    """Credits reserved for extracting the selected documents"""

    pages_to_process: Optional[float] = None
    """Total pages across the documents selected for extraction"""

    documents_selected: Optional[float] = None
    """Number of documents selected for extraction"""

    documents_total: Optional[float] = None
    """Number of documents in the dataset"""
