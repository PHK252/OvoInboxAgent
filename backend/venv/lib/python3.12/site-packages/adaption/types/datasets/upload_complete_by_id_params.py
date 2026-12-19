# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["UploadCompleteByIDParams"]


class UploadCompleteByIDParams(TypedDict, total=False):
    file_size_bytes: Required[float]
    """Size of the uploaded file in bytes (for verification)"""

    sha256: str
    """SHA-256 hex digest of the uploaded file (for integrity verification)"""
