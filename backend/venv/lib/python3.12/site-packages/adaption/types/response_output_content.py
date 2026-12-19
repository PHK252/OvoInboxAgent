# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional

from .._models import BaseModel

__all__ = ["ResponseOutputContent"]


class ResponseOutputContent(BaseModel):
    type: str
    """Content part type: `output_text` for reply text, `refusal` for a refusal."""

    text: Optional[str] = None
    """The reply text, on an `output_text` part."""

    refusal: Optional[str] = None
    """The refusal message, on a `refusal` part."""

    annotations: Optional[List[Dict[str, object]]] = None
    """
    Citations into `text`: `file_citation` for a file search source and
    `url_citation` (with `url` and `title`) for a web search source. Each covers its
    `[S#]` bracket and carries its `citation_id`.
    """
