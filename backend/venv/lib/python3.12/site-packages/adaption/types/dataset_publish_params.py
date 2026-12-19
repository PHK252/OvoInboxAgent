# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, TypedDict

__all__ = ["DatasetPublishParams"]


class DatasetPublishParams(TypedDict, total=False):
    target: Required[Literal["huggingface", "kaggle"]]
    """Destination platform for publishing the dataset"""

    target_spec: Dict[str, object]
    """Target-specific configuration (e.g. repo name for HuggingFace, slug for Kaggle)"""
