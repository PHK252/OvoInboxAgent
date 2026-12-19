# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelListParams"]


class ModelListParams(TypedDict, total=False):
    x_organization_id: Annotated[str, PropertyInfo(alias="X-Organization-Id")]

    type: Literal["hosted"]
    """
    Narrows the list to the hosted models the caller's key grants, leaving out
    harnesses and stacks. A `-direct` id is omitted rather than listed under the
    public name it serves, and a granted model the catalogue does not carry is still
    listed, without a `display_name`.
    """
