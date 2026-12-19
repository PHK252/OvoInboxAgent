# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["InputItemListParams"]


class InputItemListParams(TypedDict, total=False):
    x_organization_id: Annotated[str, PropertyInfo(alias="X-Organization-Id")]

    order: Literal["asc", "desc"]
    """Sort input items in conversation or reverse order."""

    limit: float
    """Maximum number of input items to return."""

    after: str
    """Return items after this input-item ID in the requested order."""
