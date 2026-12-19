# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "ResponseCreateParamsBase",
    "InputUnionMember1",
    "InputUnionMember1ResponseInputMessageDto",
    "Tool",
    "ToolMcpRequestToolDto",
    "ToolMcpRequestToolDtoAllowedTools",
    "ToolMcpRequestToolDtoAllowedToolsUnionMember1",
    "ToolMcpRequestToolDtoRequireApproval",
    "ToolMcpRequestToolDtoRequireApprovalUnionMember1",
    "ToolMcpRequestToolDtoRequireApprovalUnionMember1Always",
    "ToolMcpRequestToolDtoRequireApprovalUnionMember1Never",
    "ToolFileSearchToolDto",
    "ToolWebSearchToolDto",
    "ToolWebSearchToolDtoFilters",
    "ToolWebSearchToolDtoUserLocation",
    "ToolCodeExecutionToolDto",
    "ToolType",
    "ToolChoice",
    "ToolChoiceUnionMember1",
    "ResponseCreateParamsNonStreaming",
    "ResponseCreateParamsStreaming",
]


class ResponseCreateParamsBase(TypedDict, total=False):
    x_organization_id: Annotated[str, PropertyInfo(alias="X-Organization-Id")]

    traceparent: str

    model: Required[str]
    """
    Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
    (`stack:<slug>` is still accepted). A stack supplies its model and default
    tools; explicitly requested MCP tools must be enabled on the stack, while
    file_search can name any of the caller's authorized adapted datasets.
    """

    input: Union[str, Iterable[InputUnionMember1]]
    """
    Text input, or an ordered array of messages and items replayed from earlier
    responses. May be omitted when previous_response_id supplies stored conversation
    history.
    """

    instructions: str
    """System-level instructions for the model."""

    agentic_memory: bool
    """
    Use agentic memory for this request: relevant memories from earlier turns with
    this stack are added to the model instructions, and the turn may be used to
    build new memories. Omitted or null uses the stack's agentic memory setting;
    requests that do not name a stack default to false.
    """

    self_improvement: bool
    """Enable self-improvement for this request.

    Omitted or null uses the stack's setting. Only stack models accept true.
    """

    max_output_tokens: int
    """Maximum number of tokens the model may generate."""

    temperature: float
    """Sampling temperature."""

    tools: Iterable[Tool]
    """Responses API tools.

    Catalog MCP entries are hosted by Adaption; MCP entries with server_url are
    called by Adaption with caller-owned authorization; file_search runs over
    authorized adapted datasets; web_search searches the public web; code_execution
    runs in an owner-scoped, network-blocked sandbox. With `model: stack/<slug>`,
    omitted tools means the stack's configured tools (none when tool_choice is
    "none"), and an empty array means no tools; requested hosted MCP labels must be
    enabled on the stack, and file_search uses the stack dataset scope when
    dataset_ids is omitted. connector_id MCP tools are not supported.
    """

    max_tool_calls: int
    """Maximum number of first-party and MCP tool calls to run for this response.

    Once reached, the model is asked to answer without calling more tools.
    """

    store: bool
    """
    Whether Adaption should retain this response for later use with
    previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
    requires explicitly setting store to true. A stored response is kept for 30 days
    from its creation, then deleted. When an ancestor was deleted,
    previous_response_id still works, but the replayed history starts at the oldest
    response still stored. To keep the full context, resend it with
    previous_response_id set to null.
    """

    previous_response_id: str
    """A previously stored response whose input and output should precede this turn."""

    background: bool
    """Background execution is incompatible with the hosted-tool loop.

    Only false is accepted.
    """

    tool_choice: ToolChoice
    """How the model may use the attached tools.

    Omitted or `auto`, the model decides whether and how to call them. `none`
    forbids tools entirely. Naming a function demands that call: use
    `{ "type": "function", "name": "file_search" }` when an answer must be grounded
    in the attached datasets, or name `code_execution` when execution is required.
    The response fails if the model omits a demanded call.
    """


class InputUnionMember1ResponseInputMessageDto(TypedDict, total=False):
    role: Required[Literal["user", "assistant", "system", "developer"]]

    content: Required[Union[str, Iterable[Dict[str, object]]]]
    """
    Text, or an array of content parts: input_text, input_image (image_url as an
    https or base64 data URL), or input_file (file_url, or filename with base64
    file_data). Which parts a model accepts depends on the model; one that cannot
    read a part returns 400. input_file.file_id is not supported.
    """


InputUnionMember1: TypeAlias = Union[InputUnionMember1ResponseInputMessageDto, Dict[str, object]]


class ToolMcpRequestToolDtoAllowedToolsUnionMember1(TypedDict, total=False):
    tool_names: SequenceNotStr[str]

    read_only: bool


ToolMcpRequestToolDtoAllowedTools: TypeAlias = Union[SequenceNotStr[str], ToolMcpRequestToolDtoAllowedToolsUnionMember1]


class ToolMcpRequestToolDtoRequireApprovalUnionMember1Always(TypedDict, total=False):
    tool_names: SequenceNotStr[str]

    read_only: bool


class ToolMcpRequestToolDtoRequireApprovalUnionMember1Never(TypedDict, total=False):
    tool_names: SequenceNotStr[str]

    read_only: bool


class ToolMcpRequestToolDtoRequireApprovalUnionMember1(TypedDict, total=False):
    always: ToolMcpRequestToolDtoRequireApprovalUnionMember1Always

    never: ToolMcpRequestToolDtoRequireApprovalUnionMember1Never


ToolMcpRequestToolDtoRequireApproval: TypeAlias = Union[
    Literal["always", "never"], ToolMcpRequestToolDtoRequireApprovalUnionMember1
]


class ToolMcpRequestToolDto(TypedDict, total=False):
    type: Required[Literal["mcp"]]

    server_label: Required[str]
    """Label used to identify this MCP server in tool calls.

    For hosted tools, use a catalog id from GET /tools.
    """

    authorization: str
    """Authorization for this request.

    For server_url tools, this exact value is forwarded as the Authorization header.
    For hosted tools, it is the connector credential used instead of the stored
    connection. Never stored, logged or echoed back.
    """

    server_url: str
    """Caller-provided public HTTPS MCP endpoint. Adaption calls it directly."""

    server_description: str
    """Description of a caller-provided remote MCP server."""

    allowed_tools: ToolMcpRequestToolDtoAllowedTools
    """
    Narrow the connector's tools: an array of tool names, or { tool_names?,
    read_only? }. Every name must be a tool the connector exposes.
    """

    require_approval: ToolMcpRequestToolDtoRequireApproval
    """
    Which calls wait for your approval: 'always', 'never', or { always?, never? }
    tool filters. Unset uses the saved tool permission, which defaults to allow
    without approval. A call that needs approval ends the response with an
    `mcp_approval_request` item; replay the output with an `mcp_approval_response`
    input item to continue.
    """


class ToolFileSearchToolDto(TypedDict, total=False):
    type: Required[Literal["file_search"]]

    dataset_ids: SequenceNotStr[str]
    """Adapted dataset identifiers to search.

    Omit with `model: stack/<slug>` to use the datasets configured on that stack.
    """

    search_mode: Literal["vector", "lexical", "hybrid"]
    """Retrieval strategy.

    Vector is the backward-compatible default; lexical uses BM25; hybrid fuses both.
    """


class ToolWebSearchToolDtoFilters(TypedDict, total=False):
    allowed_domains: Optional[SequenceNotStr[str]]
    """Only return results from these domains or their subdomains, e.g.

    `openai.com`. A leading `https://` or `*.` is allowed; paths and ports are not.
    """


class ToolWebSearchToolDtoUserLocation(TypedDict, total=False):
    type: Optional[Literal["approximate"]]

    country: Optional[str]
    """Two-letter ISO country code. Results are biased towards this country."""

    city: Optional[str]
    """Accepted for compatibility; not used yet."""

    region: Optional[str]
    """Accepted for compatibility; not used yet."""

    timezone: Optional[str]
    """Accepted for compatibility; not used yet."""


class ToolWebSearchToolDto(TypedDict, total=False):
    type: Required[Literal["web_search"]]

    filters: Optional[ToolWebSearchToolDtoFilters]

    search_context_size: Literal["low", "medium", "high"]
    """How many search results the model gets per search: low 3, medium 5, high 10."""

    user_location: Optional[ToolWebSearchToolDtoUserLocation]


class ToolCodeExecutionToolDto(TypedDict, total=False):
    type: Required[Literal["code_execution"]]

    session_id: str
    """Opaque session identifier.

    Reuse it across responses to retain files in the same owner-scoped sandbox. Omit
    it for a session scoped to this response.
    """

    session_mode: Literal["persistent", "ephemeral"]
    """
    Persistent retains files until the idle/lifetime limit; ephemeral destroys the
    sandbox after each call.
    """


class ToolType(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Another OpenAI-compatible Responses tool forwarded to the model provider."""

    type: Required[str]


Tool: TypeAlias = Union[
    ToolMcpRequestToolDto, ToolFileSearchToolDto, ToolWebSearchToolDto, ToolCodeExecutionToolDto, ToolType
]


class ToolChoiceUnionMember1(TypedDict, total=False):
    type: Required[Literal["function"]]

    name: Required[str]


ToolChoice: TypeAlias = Union[Literal["auto", "none"], ToolChoiceUnionMember1]


class ResponseCreateParamsNonStreaming(ResponseCreateParamsBase, total=False):
    stream: Literal[False]
    """Whether to stream semantic response events using server-sent events."""


class ResponseCreateParamsStreaming(ResponseCreateParamsBase):
    stream: Required[Literal[True]]
    """Whether to stream semantic response events using server-sent events."""


ResponseCreateParams = Union[ResponseCreateParamsNonStreaming, ResponseCreateParamsStreaming]
