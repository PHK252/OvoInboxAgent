# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["DatasetGetPreprocessingCreditsResponse", "InsufficientCredits"]


class InsufficientCredits(BaseModel):
    """Present when available credits are insufficient for the extraction cost"""

    credits_required: float = FieldInfo(alias="creditsRequired")
    """Credits the extraction would reserve"""

    credits_available: float = FieldInfo(alias="creditsAvailable")
    """Credits available to the team"""


class DatasetGetPreprocessingCreditsResponse(BaseModel):
    available_credits: float = FieldInfo(alias="availableCredits")
    """User's total available credits (team balance)"""

    extraction_cost: float = FieldInfo(alias="extractionCost")
    """Estimated or actual credit cost for document extraction"""

    total_pages: float = FieldInfo(alias="totalPages")
    """Total pages across all documents (sum of page counts)"""

    total_documents: float = FieldInfo(alias="totalDocuments")
    """Total documents in the dataset"""

    completed_documents: float = FieldInfo(alias="completedDocuments")
    """Number of documents with completed extraction (page counts known)"""

    is_final: bool = FieldInfo(alias="isFinal")
    """Whether the cost is final or still an estimate.

    Before launch it is final once every document has a page count; after launch,
    once every extraction has finished.
    """

    insufficient_credits: Optional[InsufficientCredits] = FieldInfo(alias="insufficientCredits", default=None)
    """Present when available credits are insufficient for the extraction cost"""
