# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel

__all__ = ["UploadInitiateBatchResponse", "Upload"]


class Upload(BaseModel):
    file_name: str
    """Original file name"""

    upload_url: str
    """Presigned S3 upload URL"""

    s3_key: str
    """S3 key for the uploaded file"""


class UploadInitiateBatchResponse(BaseModel):
    dataset_id: str
    """Dataset ID"""

    uploads: List[Upload]
