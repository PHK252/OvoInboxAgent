# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["DatasetLaunchPreprocessingParams"]


class DatasetLaunchPreprocessingParams(TypedDict, total=False):
    pages_to_process: float
    """Maximum number of pages to process.

    Documents are included until this budget is reached. If omitted, all pages are
    processed.
    """

    documents_to_process: float
    """Maximum number of documents to process.

    If omitted, all documents are processed.
    """

    preprocessing_mode: Literal["per_document", "per_page"]
    """
    How extracted content becomes rows: `per_document` (default) makes one row per
    document, `per_page` one row per page. Omit to keep the mode already set on the
    dataset.
    """
