# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ..._types import SequenceNotStr

__all__ = ["CombineValidateParams"]


class CombineValidateParams(TypedDict, total=False):
    dataset_ids: Required[SequenceNotStr[str]]
    """Source Dataset IDs to combine.

    Must all belong to the caller’s org and be in a combinable state.
    """
