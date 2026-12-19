# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["DatasetGetPreprocessingCreditsParams"]


class DatasetGetPreprocessingCreditsParams(TypedDict, total=False):
    pages_to_process: float
    """Maximum number of pages to process.

    Documents are included until this budget is reached. If omitted, all pages are
    processed.
    """

    documents_to_process: float
    """Maximum number of documents to process.

    If omitted, all documents are processed.
    """
