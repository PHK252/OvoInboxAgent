# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ResponseIncompleteDetails"]


class ResponseIncompleteDetails(BaseModel):
    reason: Optional[str] = None
    """Why the response is incomplete."""
