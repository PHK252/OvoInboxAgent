# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DatasetListParams"]


class DatasetListParams(TypedDict, total=False):
    limit: float
    """Number of results (max 100, default 20). Used with cursor pagination."""

    cursor: str
    """Cursor from the previous response next_cursor field."""

    status: str
    """Filter by status.

    Omit or leave empty for no status filter. Cursor list: pending | running |
    awaiting_input | succeeded | failed. Offset list (page/perPage): failed |
    in_progress (or inprogress) | complete, or a legacy exact dataset status.
    complete is status ready.
    """

    q: str
    """Case-insensitive search.

    A dataset matches when the text is in its name or its description.
    """

    created_after: str
    """ISO 8601 datetime — datasets created after this time."""

    created_before: str
    """ISO 8601 datetime — datasets created before this time."""

    sort: str
    """Sort field: created_at | updated_at | name (default: created_at)."""

    sort_direction: str
    """Sort direction: asc | desc (default: desc)."""

    created_by_user_id: str
    """Filter datasets by creator.

    The user must belong to the same team as the caller.
    """

    type: str
    """
    Filter by how the dataset was created: original | combined | augmented |
    invented. Omit or leave empty for no type filter.
    """
