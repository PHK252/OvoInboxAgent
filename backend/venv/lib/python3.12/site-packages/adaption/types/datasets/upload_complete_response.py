# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["UploadCompleteResponse"]


class UploadCompleteResponse(BaseModel):
    dataset_id: str
    """ID of the newly created dataset"""

    status: Optional[str] = None
    """Dataset status after `POST /upload/complete`.

    `preprocessing_failed` when the uploaded files do not share one column schema.
    Omitted by provider initiate endpoints, which finish in the background.
    """
