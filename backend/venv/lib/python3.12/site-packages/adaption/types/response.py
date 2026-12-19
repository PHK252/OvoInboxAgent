# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .response_error import ResponseError
from .response_usage import ResponseUsage
from .response_output_item import ResponseOutputItem
from .response_incomplete_details import ResponseIncompleteDetails

__all__ = ["Response"]


class Response(BaseModel):
    id: str

    object: Literal["response"]

    created_at: Optional[int] = None
    """Unix timestamp (in seconds) when the response was created."""

    status: Literal["completed", "failed", "in_progress", "cancelled", "queued", "incomplete"]

    model: str
    """Public name of the model that generated the response."""

    output: List[ResponseOutputItem]
    """Items the model generated, in order."""

    output_text: str
    """The text of every `output_text` part in `output`, joined.

    Reasoning and tool calls are excluded.
    """

    error: Optional[ResponseError] = None

    incomplete_details: Optional[ResponseIncompleteDetails] = None

    usage: Optional[ResponseUsage] = None

    previous_response_id: Optional[str] = None
    """The response this one continues, if any."""

    store: Optional[bool] = None
    """Whether the response is stored for later retrieval."""

    metadata: Optional[Dict[str, str]] = None
