# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .custom_eval import CustomEval

__all__ = ["CustomEvalListResponse"]


class CustomEvalListResponse(BaseModel):
    items: List[CustomEval]
