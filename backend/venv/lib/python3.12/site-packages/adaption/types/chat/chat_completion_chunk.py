# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .chat_completion_usage import ChatCompletionUsage

__all__ = ["ChatCompletionChunk", "Choice", "ChoiceDelta", "ChoiceDeltaToolCall", "ChoiceDeltaToolCallFunction"]


class ChoiceDeltaToolCallFunction(BaseModel):
    name: Optional[str] = None

    arguments: Optional[str] = None
    """The next piece of the arguments."""


class ChoiceDeltaToolCall(BaseModel):
    index: int

    id: Optional[str] = None

    type: Optional[Literal["function"]] = None

    function: Optional[ChoiceDeltaToolCallFunction] = None


class ChoiceDelta(BaseModel):
    role: Optional[Literal["assistant"]] = None

    content: Optional[str] = None

    refusal: Optional[str] = None

    reasoning_content: Optional[str] = None

    tool_calls: Optional[List[ChoiceDeltaToolCall]] = None


class Choice(BaseModel):
    index: Literal[0]

    finish_reason: Optional[Literal["stop", "length", "tool_calls", "content_filter", "function_call"]] = None

    delta: ChoiceDelta


class ChatCompletionChunk(BaseModel):
    id: str

    object: Literal["chat.completion.chunk"]

    created: int
    """Unix time in seconds."""

    model: str

    system_fingerprint: Optional[str] = None

    choices: List[Choice]
    """Empty on the final usage chunk."""

    usage: Optional[ChatCompletionUsage] = None
    """Set on the final chunk when `stream_options.include_usage` is true."""
