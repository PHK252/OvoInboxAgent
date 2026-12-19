# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["DatasetGetExportLinksResponse"]


class DatasetGetExportLinksResponse(BaseModel):
    huggingface: Optional[str] = None
    """URL of the dataset on Hugging Face, if a successful export exists"""

    kaggle: Optional[str] = None
    """URL of the dataset on Kaggle, if a successful export exists"""

    google_sheets: Optional[str] = None
    """URL of the Google Spreadsheet, if a successful export exists"""
