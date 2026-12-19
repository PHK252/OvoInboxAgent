# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from ..._types import SequenceNotStr

__all__ = [
    "CompletionCreateParamsBase",
    "Message",
    "MessageChatCompletionSystemMessageDto",
    "MessageChatCompletionSystemMessageDtoContentUnionMember1",
    "MessageChatCompletionDeveloperMessageDto",
    "MessageChatCompletionDeveloperMessageDtoContentUnionMember1",
    "MessageChatCompletionUserMessageDto",
    "MessageChatCompletionUserMessageDtoContentUnionMember1",
    "MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionTextPartDto",
    "MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionImagePartDto",
    "MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionImagePartDtoImageURL",
    "MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionFilePartDto",
    "MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionFilePartDtoFile",
    "MessageChatCompletionAssistantMessageDto",
    "MessageChatCompletionAssistantMessageDtoContentUnionMember1",
    "MessageChatCompletionAssistantMessageDtoToolCall",
    "MessageChatCompletionAssistantMessageDtoToolCallFunction",
    "MessageChatCompletionToolMessageDto",
    "MessageChatCompletionToolMessageDtoContentUnionMember1",
    "Tool",
    "ToolFunction",
    "ToolChoice",
    "ToolChoiceChatCompletionNamedToolChoiceDto",
    "ToolChoiceChatCompletionNamedToolChoiceDtoFunction",
    "ResponseFormat",
    "ResponseFormatJsonSchema",
    "StreamOptions",
    "CompletionCreateParamsNonStreaming",
    "CompletionCreateParamsStreaming",
]


class CompletionCreateParamsBase(TypedDict, total=False):
    model: Required[str]
    """A model id from `GET /models`."""

    messages: Required[Iterable[Message]]

    tools: Iterable[Tool]

    tool_choice: ToolChoice
    """Requires `tools`. A named function must be one of `tools`."""

    parallel_tool_calls: bool

    response_format: ResponseFormat

    reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"]
    """How much the model reasons before answering.

    Levels vary by model; `max` is beyond OpenAI's set and is supported by GLM and
    DeepSeek V4.
    """

    stream_options: StreamOptions
    """Requires `stream: true`."""

    max_tokens: int
    """Do not send together with `max_completion_tokens`."""

    max_completion_tokens: int
    """Output token limit, reasoning included. Do not send together with `max_tokens`."""

    temperature: float

    top_p: float

    frequency_penalty: float

    presence_penalty: float

    seed: int

    stop: Union[str, SequenceNotStr[str]]

    metadata: Dict[str, str]
    """Up to 16 string pairs (keys up to 64 characters).

    Kept with a stored completion; never sent to the model provider.
    """

    user: str
    """Accepted for OpenAI compatibility; not sent to the model provider."""

    safety_identifier: str
    """Accepted for OpenAI compatibility; not sent to the model provider."""

    store: bool
    """Keep the completion so it can be retrieved later."""


class MessageChatCompletionSystemMessageDtoContentUnionMember1(TypedDict, total=False):
    type: Required[Literal["text"]]

    text: Required[str]


class MessageChatCompletionSystemMessageDto(TypedDict, total=False):
    role: Required[Literal["system"]]

    content: Required[Union[str, Iterable[MessageChatCompletionSystemMessageDtoContentUnionMember1]]]
    """Text, or a list of text parts."""

    name: str


class MessageChatCompletionDeveloperMessageDtoContentUnionMember1(TypedDict, total=False):
    type: Required[Literal["text"]]

    text: Required[str]


class MessageChatCompletionDeveloperMessageDto(TypedDict, total=False):
    role: Required[Literal["developer"]]

    content: Required[Union[str, Iterable[MessageChatCompletionDeveloperMessageDtoContentUnionMember1]]]
    """Text, or a list of text parts."""

    name: str


class MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionTextPartDto(TypedDict, total=False):
    type: Required[Literal["text"]]

    text: Required[str]


class MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionImagePartDtoImageURL(TypedDict, total=False):
    url: Required[str]
    """An https URL or an inline `data:image/...` URL."""

    detail: Literal["auto", "low", "high"]


class MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionImagePartDto(TypedDict, total=False):
    type: Required[Literal["image_url"]]

    image_url: Required[MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionImagePartDtoImageURL]


class MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionFilePartDtoFile(TypedDict, total=False):
    file_data: Required[str]
    """The file as an inline data URL. File IDs are not supported."""

    filename: Required[str]


class MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionFilePartDto(TypedDict, total=False):
    type: Required[Literal["file"]]

    file: Required[MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionFilePartDtoFile]


MessageChatCompletionUserMessageDtoContentUnionMember1: TypeAlias = Union[
    MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionTextPartDto,
    MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionImagePartDto,
    MessageChatCompletionUserMessageDtoContentUnionMember1ChatCompletionFilePartDto,
]


class MessageChatCompletionUserMessageDto(TypedDict, total=False):
    role: Required[Literal["user"]]

    content: Required[Union[str, Iterable[MessageChatCompletionUserMessageDtoContentUnionMember1]]]
    """Text, or a list of text, image and file parts."""

    name: str


class MessageChatCompletionAssistantMessageDtoContentUnionMember1(TypedDict, total=False):
    type: Required[Literal["text"]]

    text: Required[str]


class MessageChatCompletionAssistantMessageDtoToolCallFunction(TypedDict, total=False):
    name: Required[str]

    arguments: Required[str]
    """The arguments as a JSON-encoded string."""


class MessageChatCompletionAssistantMessageDtoToolCall(TypedDict, total=False):
    id: Required[str]

    type: Required[Literal["function"]]

    function: Required[MessageChatCompletionAssistantMessageDtoToolCallFunction]


class MessageChatCompletionAssistantMessageDto(TypedDict, total=False):
    role: Required[Literal["assistant"]]

    content: Union[str, Iterable[MessageChatCompletionAssistantMessageDtoContentUnionMember1], None]
    """Null when the turn is only tool calls.

    A turn needs content, a refusal, reasoning or tool_calls.
    """

    name: str

    refusal: Optional[str]

    tool_calls: Iterable[MessageChatCompletionAssistantMessageDtoToolCall]

    reasoning_content: Optional[str]
    """The model's earlier reasoning, replayed so it can continue from it."""

    reasoning: Optional[str]
    """Alias of `reasoning_content`."""


class MessageChatCompletionToolMessageDtoContentUnionMember1(TypedDict, total=False):
    type: Required[Literal["text"]]

    text: Required[str]


class MessageChatCompletionToolMessageDto(TypedDict, total=False):
    role: Required[Literal["tool"]]

    content: Required[Union[str, Iterable[MessageChatCompletionToolMessageDtoContentUnionMember1]]]
    """Text, or a list of text parts."""

    tool_call_id: Required[str]


Message: TypeAlias = Union[
    MessageChatCompletionSystemMessageDto,
    MessageChatCompletionDeveloperMessageDto,
    MessageChatCompletionUserMessageDto,
    MessageChatCompletionAssistantMessageDto,
    MessageChatCompletionToolMessageDto,
]


class ToolFunction(TypedDict, total=False):
    name: Required[str]

    description: str

    parameters: Dict[str, object]
    """The function parameters as a JSON Schema object."""

    strict: Optional[bool]


class Tool(TypedDict, total=False):
    type: Required[Literal["function"]]
    """Only function tools are supported."""

    function: Required[ToolFunction]


class ToolChoiceChatCompletionNamedToolChoiceDtoFunction(TypedDict, total=False):
    name: Required[str]


class ToolChoiceChatCompletionNamedToolChoiceDto(TypedDict, total=False):
    type: Required[Literal["function"]]

    function: Required[ToolChoiceChatCompletionNamedToolChoiceDtoFunction]


ToolChoice: TypeAlias = Union[Literal["none", "auto", "required"], ToolChoiceChatCompletionNamedToolChoiceDto]


class ResponseFormatJsonSchema(TypedDict, total=False):
    """Required when `type` is `json_schema`, and only then."""

    name: Required[str]

    description: str

    schema: Dict[str, object]

    strict: Optional[bool]


class ResponseFormat(TypedDict, total=False):
    type: Required[Literal["text", "json_object", "json_schema"]]

    json_schema: ResponseFormatJsonSchema
    """Required when `type` is `json_schema`, and only then."""


class StreamOptions(TypedDict, total=False):
    """Requires `stream: true`."""

    include_usage: bool
    """Send a final chunk carrying token usage."""


class CompletionCreateParamsNonStreaming(CompletionCreateParamsBase, total=False):
    stream: Literal[False]
    """Stream the reply as server-sent events."""


class CompletionCreateParamsStreaming(CompletionCreateParamsBase):
    stream: Required[Literal[True]]
    """Stream the reply as server-sent events."""


CompletionCreateParams = Union[CompletionCreateParamsNonStreaming, CompletionCreateParamsStreaming]
