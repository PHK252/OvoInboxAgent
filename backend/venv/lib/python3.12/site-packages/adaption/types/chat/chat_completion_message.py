# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["ChatCompletionMessage", "ToolCall", "ToolCallFunction"]


class ToolCallFunction(BaseModel):
    name: str

    arguments: str
    """The arguments as a JSON-encoded string."""


class ToolCall(BaseModel):
    id: str

    type: Literal["function"]

    function: ToolCallFunction


class ChatCompletionMessage(BaseModel):
    role: Literal["assistant"]

    content: Optional[str] = None

    refusal: Optional[str] = None

    reasoning_content: Optional[str] = None
    """The model's reasoning, for models that reason."""

    tool_calls: Optional[List[ToolCall]] = None
