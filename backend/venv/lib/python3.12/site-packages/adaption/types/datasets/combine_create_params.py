# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._types import SequenceNotStr
from ..._utils import PropertyInfo

__all__ = ["CombineCreateParams"]


class CombineCreateParams(TypedDict, total=False):
    idempotency_key: Annotated[str, PropertyInfo(alias="Idempotency-Key")]

    dataset_ids: Required[SequenceNotStr[str]]
    """Source Dataset IDs to combine.

    Must all belong to the caller’s org and be in a combinable state.
    """

    name: Required[str]
    """User-supplied name for the merged Dataset. Surfaced in the dataset list."""
