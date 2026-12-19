# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["DatasetDownloadParams"]


class DatasetDownloadParams(TypedDict, total=False):
    file_format: Annotated[Literal["csv", "json", "jsonl", "parquet"], PropertyInfo(alias="fileFormat")]
    """Output file format. Defaults to `csv` if omitted."""
