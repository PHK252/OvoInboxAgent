# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = ["UploadInitiateBatchParams", "File"]


class UploadInitiateBatchParams(TypedDict, total=False):
    name: Required[str]
    """Human-readable name for the dataset"""

    files: Required[Iterable[File]]
    """List of files to upload.

    A single batch must be homogeneous: either all document formats (pdf, docx,
    pptx, xlsx, html, zip) or all tabular formats (csv, json, jsonl, parquet).
    Mixing the two is rejected because the two pipelines use different credit models
    and preprocessing stages. TXT files are permissive: they may be included in
    either kind of batch (or alone, producing a tabular dataset). complete-batch
    converts TXT contents to csv/jsonl and merges them into the resulting dataset.
    """


class File(TypedDict, total=False):
    file_name: Required[str]
    """Original file name"""

    file_format: Required[
        Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"]
    ]
    """Format of the file"""

    file_size_bytes: Required[float]
    """File size in bytes"""
