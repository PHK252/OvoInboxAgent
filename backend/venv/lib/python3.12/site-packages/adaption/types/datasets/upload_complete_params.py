# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["UploadCompleteParams"]


class UploadCompleteParams(TypedDict, total=False):
    s3_key: Required[str]
    """S3 object key returned in the pre-signed URL response from /upload/initiate"""

    name: Required[str]
    """Human-readable name for the dataset"""

    file_format: Required[
        Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"]
    ]
    """Format of the uploaded file"""

    file_size_bytes: Required[float]
    """Size of the uploaded file in bytes"""
