# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["DatasetCreateResponse", "UploadInstructions"]


class UploadInstructions(BaseModel):
    """Upload instructions for file sources. PUT your file to the provided URL."""

    url: str
    """Pre-signed URL for uploading the file"""

    method: str
    """HTTP method to use"""

    s3_key: str
    """
    S3 object key — pass this back in the complete request if needed for
    verification
    """


class DatasetCreateResponse(BaseModel):
    dataset_id: str
    """ID of the newly created dataset"""

    status: str
    """Current dataset status"""

    upload_instructions: Optional[UploadInstructions] = None
    """Upload instructions for file sources. PUT your file to the provided URL."""
