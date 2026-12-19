# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .chat_completion_usage import ChatCompletionUsage
from .chat_completion_message import ChatCompletionMessage

__all__ = ["ChatCompletion", "Choice"]


class Choice(BaseModel):
    index: Literal[0]

    finish_reason: Literal["stop", "length", "tool_calls", "content_filter", "function_call"]

    message: ChatCompletionMessage


class ChatCompletion(BaseModel):
    id: str

    object: Literal["chat.completion"]

    created: int
    """Unix time in seconds."""

    model: str

    system_fingerprint: Optional[str] = None

    choices: List[Choice]

    usage: ChatCompletionUsage
