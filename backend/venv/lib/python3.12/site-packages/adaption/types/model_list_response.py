# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["ModelListResponse", "Data"]


class Data(BaseModel):
    id: str
    """Model identifier accepted by the responses endpoint."""

    created: int
    """Unix timestamp when the model was created."""

    object: Literal["model"]

    owned_by: str
    """Organization that owns the model."""

    display_name: Optional[str] = None
    """Human-readable name, when the model is one the platform catalogues."""

    shutdown_date: Optional[str] = None
    """Date when the model will be shut down, if announced."""


class ModelListResponse(BaseModel):
    object: Literal["list"]

    data: List[Data]
