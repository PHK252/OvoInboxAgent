# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["UploadInitiateParams"]


class UploadInitiateParams(TypedDict, total=False):
    name: Required[str]
    """Human-readable name for the dataset"""

    file_format: Required[
        Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"]
    ]
    """Format of the file being uploaded"""
