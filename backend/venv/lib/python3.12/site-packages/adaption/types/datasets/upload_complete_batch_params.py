# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = ["UploadCompleteBatchParams", "File"]


class UploadCompleteBatchParams(TypedDict, total=False):
    dataset_id: Required[str]
    """Dataset ID from initiate-batch"""

    files: Required[Iterable[File]]


class File(TypedDict, total=False):
    s3_key: Required[str]
    """S3 key returned from initiate-batch"""

    file_name: Required[str]
    """Original file name"""

    file_format: Required[
        Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"]
    ]
    """File format"""

    file_size_bytes: Required[float]
    """File size in bytes"""
