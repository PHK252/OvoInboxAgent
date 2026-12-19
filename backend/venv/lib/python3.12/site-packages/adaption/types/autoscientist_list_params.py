# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["AutoscientistListParams"]


class AutoscientistListParams(TypedDict, total=False):
    limit: float
    """Page size (max 100, default 20)."""

    cursor: str
    """next_cursor from a previous page."""

    dataset_id: str
    """Only runs for this dataset."""
