# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel
from .response import Response
from .response_output_item import ResponseOutputItem

__all__ = ["ResponseStreamEvent"]


class ResponseStreamEvent(BaseModel):
    type: str
    """
    Event type, such as `response.created`, `response.output_text.delta` or
    `response.completed`. Fields beyond the ones listed depend on the type.
    """

    sequence_number: Optional[int] = None

    response: Optional[Response] = None
    """The response so far, on `response.*` lifecycle events."""

    delta: Optional[str] = None
    """The text added, on `*.delta` events."""

    item: Optional[ResponseOutputItem] = None
    """The output item, on `response.output_item.*` events."""

    output_index: Optional[int] = None

    item_id: Optional[str] = None
    """Identifier of the output item the event belongs to."""

    content_index: Optional[int] = None

    text: Optional[str] = None
    """The complete text, on `*.done` text events."""
