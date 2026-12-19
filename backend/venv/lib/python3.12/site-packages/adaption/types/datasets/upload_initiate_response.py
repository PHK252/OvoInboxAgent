# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from ..._models import BaseModel

__all__ = ["UploadInitiateResponse"]


class UploadInitiateResponse(BaseModel):
    upload_url: str
    """Pre-signed S3 URL — upload the file directly to this URL via HTTP PUT"""
