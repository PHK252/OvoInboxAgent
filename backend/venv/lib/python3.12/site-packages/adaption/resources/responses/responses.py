# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, overload

import httpx

from ...types import response_create_params
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, required_args, maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .input_items import (
    InputItemsResource,
    AsyncInputItemsResource,
    InputItemsResourceWithRawResponse,
    AsyncInputItemsResourceWithRawResponse,
    InputItemsResourceWithStreamingResponse,
    AsyncInputItemsResourceWithStreamingResponse,
)
from ..._streaming import Stream, AsyncStream
from ..._base_client import make_request_options
from ...types.response import Response
from ...types.response_stream_event import ResponseStreamEvent
from ...types.response_delete_response import ResponseDeleteResponse

__all__ = ["ResponsesResource", "AsyncResponsesResource"]


class ResponsesResource(SyncAPIResource):
    @cached_property
    def input_items(self) -> InputItemsResource:
        return InputItemsResource(self._client)

    @cached_property
    def with_raw_response(self) -> ResponsesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return ResponsesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ResponsesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return ResponsesResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: Literal[False] | Omit = omit,
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response:
        """
        Creates a Responses API response through the inference gateway.

        Args:
          model: Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
              (`stack:<slug>` is still accepted). A stack supplies its model and default
              tools; explicitly requested MCP tools must be enabled on the stack, while
              file_search can name any of the caller's authorized adapted datasets.

          input: Text input, or an ordered array of messages and items replayed from earlier
              responses. May be omitted when previous_response_id supplies stored conversation
              history.

          instructions: System-level instructions for the model.

          agentic_memory: Use agentic memory for this request: relevant memories from earlier turns with
              this stack are added to the model instructions, and the turn may be used to
              build new memories. Omitted or null uses the stack's agentic memory setting;
              requests that do not name a stack default to false.

          self_improvement: Enable self-improvement for this request. Omitted or null uses the stack's
              setting. Only stack models accept true.

          max_output_tokens: Maximum number of tokens the model may generate.

          temperature: Sampling temperature.

          stream: Whether to stream semantic response events using server-sent events.

          tools: Responses API tools. Catalog MCP entries are hosted by Adaption; MCP entries
              with server_url are called by Adaption with caller-owned authorization;
              file_search runs over authorized adapted datasets; web_search searches the
              public web; code_execution runs in an owner-scoped, network-blocked sandbox.
              With `model: stack/<slug>`, omitted tools means the stack's configured tools
              (none when tool_choice is "none"), and an empty array means no tools; requested
              hosted MCP labels must be enabled on the stack, and file_search uses the stack
              dataset scope when dataset_ids is omitted. connector_id MCP tools are not
              supported.

          max_tool_calls: Maximum number of first-party and MCP tool calls to run for this response. Once
              reached, the model is asked to answer without calling more tools.

          store: Whether Adaption should retain this response for later use with
              previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
              requires explicitly setting store to true. A stored response is kept for 30 days
              from its creation, then deleted. When an ancestor was deleted,
              previous_response_id still works, but the replayed history starts at the oldest
              response still stored. To keep the full context, resend it with
              previous_response_id set to null.

          previous_response_id: A previously stored response whose input and output should precede this turn.

          background: Background execution is incompatible with the hosted-tool loop. Only false is
              accepted.

          tool_choice: How the model may use the attached tools. Omitted or `auto`, the model decides
              whether and how to call them. `none` forbids tools entirely. Naming a function
              demands that call: use `{ "type": "function", "name": "file_search" }` when an
              answer must be grounded in the attached datasets, or name `code_execution` when
              execution is required. The response fails if the model omits a demanded call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: Literal[True],
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream[ResponseStreamEvent]:
        """
        Creates a Responses API response through the inference gateway.

        Args:
          model: Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
              (`stack:<slug>` is still accepted). A stack supplies its model and default
              tools; explicitly requested MCP tools must be enabled on the stack, while
              file_search can name any of the caller's authorized adapted datasets.

          input: Text input, or an ordered array of messages and items replayed from earlier
              responses. May be omitted when previous_response_id supplies stored conversation
              history.

          instructions: System-level instructions for the model.

          agentic_memory: Use agentic memory for this request: relevant memories from earlier turns with
              this stack are added to the model instructions, and the turn may be used to
              build new memories. Omitted or null uses the stack's agentic memory setting;
              requests that do not name a stack default to false.

          self_improvement: Enable self-improvement for this request. Omitted or null uses the stack's
              setting. Only stack models accept true.

          max_output_tokens: Maximum number of tokens the model may generate.

          temperature: Sampling temperature.

          stream: Whether to stream semantic response events using server-sent events.

          tools: Responses API tools. Catalog MCP entries are hosted by Adaption; MCP entries
              with server_url are called by Adaption with caller-owned authorization;
              file_search runs over authorized adapted datasets; web_search searches the
              public web; code_execution runs in an owner-scoped, network-blocked sandbox.
              With `model: stack/<slug>`, omitted tools means the stack's configured tools
              (none when tool_choice is "none"), and an empty array means no tools; requested
              hosted MCP labels must be enabled on the stack, and file_search uses the stack
              dataset scope when dataset_ids is omitted. connector_id MCP tools are not
              supported.

          max_tool_calls: Maximum number of first-party and MCP tool calls to run for this response. Once
              reached, the model is asked to answer without calling more tools.

          store: Whether Adaption should retain this response for later use with
              previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
              requires explicitly setting store to true. A stored response is kept for 30 days
              from its creation, then deleted. When an ancestor was deleted,
              previous_response_id still works, but the replayed history starts at the oldest
              response still stored. To keep the full context, resend it with
              previous_response_id set to null.

          previous_response_id: A previously stored response whose input and output should precede this turn.

          background: Background execution is incompatible with the hosted-tool loop. Only false is
              accepted.

          tool_choice: How the model may use the attached tools. Omitted or `auto`, the model decides
              whether and how to call them. `none` forbids tools entirely. Naming a function
              demands that call: use `{ "type": "function", "name": "file_search" }` when an
              answer must be grounded in the attached datasets, or name `code_execution` when
              execution is required. The response fails if the model omits a demanded call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: bool,
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response | Stream[ResponseStreamEvent]:
        """
        Creates a Responses API response through the inference gateway.

        Args:
          model: Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
              (`stack:<slug>` is still accepted). A stack supplies its model and default
              tools; explicitly requested MCP tools must be enabled on the stack, while
              file_search can name any of the caller's authorized adapted datasets.

          input: Text input, or an ordered array of messages and items replayed from earlier
              responses. May be omitted when previous_response_id supplies stored conversation
              history.

          instructions: System-level instructions for the model.

          agentic_memory: Use agentic memory for this request: relevant memories from earlier turns with
              this stack are added to the model instructions, and the turn may be used to
              build new memories. Omitted or null uses the stack's agentic memory setting;
              requests that do not name a stack default to false.

          self_improvement: Enable self-improvement for this request. Omitted or null uses the stack's
              setting. Only stack models accept true.

          max_output_tokens: Maximum number of tokens the model may generate.

          temperature: Sampling temperature.

          stream: Whether to stream semantic response events using server-sent events.

          tools: Responses API tools. Catalog MCP entries are hosted by Adaption; MCP entries
              with server_url are called by Adaption with caller-owned authorization;
              file_search runs over authorized adapted datasets; web_search searches the
              public web; code_execution runs in an owner-scoped, network-blocked sandbox.
              With `model: stack/<slug>`, omitted tools means the stack's configured tools
              (none when tool_choice is "none"), and an empty array means no tools; requested
              hosted MCP labels must be enabled on the stack, and file_search uses the stack
              dataset scope when dataset_ids is omitted. connector_id MCP tools are not
              supported.

          max_tool_calls: Maximum number of first-party and MCP tool calls to run for this response. Once
              reached, the model is asked to answer without calling more tools.

          store: Whether Adaption should retain this response for later use with
              previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
              requires explicitly setting store to true. A stored response is kept for 30 days
              from its creation, then deleted. When an ancestor was deleted,
              previous_response_id still works, but the replayed history starts at the oldest
              response still stored. To keep the full context, resend it with
              previous_response_id set to null.

          previous_response_id: A previously stored response whose input and output should precede this turn.

          background: Background execution is incompatible with the hosted-tool loop. Only false is
              accepted.

          tool_choice: How the model may use the attached tools. Omitted or `auto`, the model decides
              whether and how to call them. `none` forbids tools entirely. Naming a function
              demands that call: use `{ "type": "function", "name": "file_search" }` when an
              answer must be grounded in the attached datasets, or name `code_execution` when
              execution is required. The response fails if the model omits a demanded call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model"], ["model", "stream"])
    def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: Literal[False] | Literal[True] | Omit = omit,
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response | Stream[ResponseStreamEvent]:
        extra_headers = {
            **strip_not_given(
                {
                    "X-Organization-Id": x_organization_id,
                    "traceparent": traceparent,
                }
            ),
            **(extra_headers or {}),
        }
        return self._post(
            "/api/v1/responses",
            body=maybe_transform(
                {
                    "model": model,
                    "input": input,
                    "instructions": instructions,
                    "agentic_memory": agentic_memory,
                    "self_improvement": self_improvement,
                    "max_output_tokens": max_output_tokens,
                    "temperature": temperature,
                    "stream": stream,
                    "tools": tools,
                    "max_tool_calls": max_tool_calls,
                    "store": store,
                    "previous_response_id": previous_response_id,
                    "background": background,
                    "tool_choice": tool_choice,
                },
                response_create_params.ResponseCreateParamsStreaming
                if stream
                else response_create_params.ResponseCreateParamsNonStreaming,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Response,
            stream=stream or False,
            stream_cls=Stream[ResponseStreamEvent],
        )

    def retrieve(
        self,
        response_id: str,
        *,
        x_organization_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response:
        """
        Retrieves a tenant-scoped stored Responses API response.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not response_id:
            raise ValueError(f"Expected a non-empty value for `response_id` but received {response_id!r}")
        extra_headers = {**strip_not_given({"X-Organization-Id": x_organization_id}), **(extra_headers or {})}
        return self._get(
            path_template("/api/v1/responses/{response_id}", response_id=response_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Response,
        )

    def delete(
        self,
        response_id: str,
        *,
        x_organization_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ResponseDeleteResponse:
        """Deletes a stored response and its input and output items.

        Responses that chain
        from it stay retrievable. A create request whose `previous_response_id` chain
        passes through the deleted response still works, but the replayed history starts
        after the deleted response. A response that is still in progress is not stored
        yet and returns 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not response_id:
            raise ValueError(f"Expected a non-empty value for `response_id` but received {response_id!r}")
        extra_headers = {**strip_not_given({"X-Organization-Id": x_organization_id}), **(extra_headers or {})}
        return self._delete(
            path_template("/api/v1/responses/{response_id}", response_id=response_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ResponseDeleteResponse,
        )


class AsyncResponsesResource(AsyncAPIResource):
    @cached_property
    def input_items(self) -> AsyncInputItemsResource:
        return AsyncInputItemsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncResponsesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return AsyncResponsesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncResponsesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return AsyncResponsesResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: Literal[False] | Omit = omit,
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response:
        """
        Creates a Responses API response through the inference gateway.

        Args:
          model: Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
              (`stack:<slug>` is still accepted). A stack supplies its model and default
              tools; explicitly requested MCP tools must be enabled on the stack, while
              file_search can name any of the caller's authorized adapted datasets.

          input: Text input, or an ordered array of messages and items replayed from earlier
              responses. May be omitted when previous_response_id supplies stored conversation
              history.

          instructions: System-level instructions for the model.

          agentic_memory: Use agentic memory for this request: relevant memories from earlier turns with
              this stack are added to the model instructions, and the turn may be used to
              build new memories. Omitted or null uses the stack's agentic memory setting;
              requests that do not name a stack default to false.

          self_improvement: Enable self-improvement for this request. Omitted or null uses the stack's
              setting. Only stack models accept true.

          max_output_tokens: Maximum number of tokens the model may generate.

          temperature: Sampling temperature.

          stream: Whether to stream semantic response events using server-sent events.

          tools: Responses API tools. Catalog MCP entries are hosted by Adaption; MCP entries
              with server_url are called by Adaption with caller-owned authorization;
              file_search runs over authorized adapted datasets; web_search searches the
              public web; code_execution runs in an owner-scoped, network-blocked sandbox.
              With `model: stack/<slug>`, omitted tools means the stack's configured tools
              (none when tool_choice is "none"), and an empty array means no tools; requested
              hosted MCP labels must be enabled on the stack, and file_search uses the stack
              dataset scope when dataset_ids is omitted. connector_id MCP tools are not
              supported.

          max_tool_calls: Maximum number of first-party and MCP tool calls to run for this response. Once
              reached, the model is asked to answer without calling more tools.

          store: Whether Adaption should retain this response for later use with
              previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
              requires explicitly setting store to true. A stored response is kept for 30 days
              from its creation, then deleted. When an ancestor was deleted,
              previous_response_id still works, but the replayed history starts at the oldest
              response still stored. To keep the full context, resend it with
              previous_response_id set to null.

          previous_response_id: A previously stored response whose input and output should precede this turn.

          background: Background execution is incompatible with the hosted-tool loop. Only false is
              accepted.

          tool_choice: How the model may use the attached tools. Omitted or `auto`, the model decides
              whether and how to call them. `none` forbids tools entirely. Naming a function
              demands that call: use `{ "type": "function", "name": "file_search" }` when an
              answer must be grounded in the attached datasets, or name `code_execution` when
              execution is required. The response fails if the model omits a demanded call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: Literal[True],
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncStream[ResponseStreamEvent]:
        """
        Creates a Responses API response through the inference gateway.

        Args:
          model: Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
              (`stack:<slug>` is still accepted). A stack supplies its model and default
              tools; explicitly requested MCP tools must be enabled on the stack, while
              file_search can name any of the caller's authorized adapted datasets.

          input: Text input, or an ordered array of messages and items replayed from earlier
              responses. May be omitted when previous_response_id supplies stored conversation
              history.

          instructions: System-level instructions for the model.

          agentic_memory: Use agentic memory for this request: relevant memories from earlier turns with
              this stack are added to the model instructions, and the turn may be used to
              build new memories. Omitted or null uses the stack's agentic memory setting;
              requests that do not name a stack default to false.

          self_improvement: Enable self-improvement for this request. Omitted or null uses the stack's
              setting. Only stack models accept true.

          max_output_tokens: Maximum number of tokens the model may generate.

          temperature: Sampling temperature.

          stream: Whether to stream semantic response events using server-sent events.

          tools: Responses API tools. Catalog MCP entries are hosted by Adaption; MCP entries
              with server_url are called by Adaption with caller-owned authorization;
              file_search runs over authorized adapted datasets; web_search searches the
              public web; code_execution runs in an owner-scoped, network-blocked sandbox.
              With `model: stack/<slug>`, omitted tools means the stack's configured tools
              (none when tool_choice is "none"), and an empty array means no tools; requested
              hosted MCP labels must be enabled on the stack, and file_search uses the stack
              dataset scope when dataset_ids is omitted. connector_id MCP tools are not
              supported.

          max_tool_calls: Maximum number of first-party and MCP tool calls to run for this response. Once
              reached, the model is asked to answer without calling more tools.

          store: Whether Adaption should retain this response for later use with
              previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
              requires explicitly setting store to true. A stored response is kept for 30 days
              from its creation, then deleted. When an ancestor was deleted,
              previous_response_id still works, but the replayed history starts at the oldest
              response still stored. To keep the full context, resend it with
              previous_response_id set to null.

          previous_response_id: A previously stored response whose input and output should precede this turn.

          background: Background execution is incompatible with the hosted-tool loop. Only false is
              accepted.

          tool_choice: How the model may use the attached tools. Omitted or `auto`, the model decides
              whether and how to call them. `none` forbids tools entirely. Naming a function
              demands that call: use `{ "type": "function", "name": "file_search" }` when an
              answer must be grounded in the attached datasets, or name `code_execution` when
              execution is required. The response fails if the model omits a demanded call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: bool,
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response | AsyncStream[ResponseStreamEvent]:
        """
        Creates a Responses API response through the inference gateway.

        Args:
          model: Hosted model identifier, or `stack/<slug>` to call one of your inference stacks
              (`stack:<slug>` is still accepted). A stack supplies its model and default
              tools; explicitly requested MCP tools must be enabled on the stack, while
              file_search can name any of the caller's authorized adapted datasets.

          input: Text input, or an ordered array of messages and items replayed from earlier
              responses. May be omitted when previous_response_id supplies stored conversation
              history.

          instructions: System-level instructions for the model.

          agentic_memory: Use agentic memory for this request: relevant memories from earlier turns with
              this stack are added to the model instructions, and the turn may be used to
              build new memories. Omitted or null uses the stack's agentic memory setting;
              requests that do not name a stack default to false.

          self_improvement: Enable self-improvement for this request. Omitted or null uses the stack's
              setting. Only stack models accept true.

          max_output_tokens: Maximum number of tokens the model may generate.

          temperature: Sampling temperature.

          stream: Whether to stream semantic response events using server-sent events.

          tools: Responses API tools. Catalog MCP entries are hosted by Adaption; MCP entries
              with server_url are called by Adaption with caller-owned authorization;
              file_search runs over authorized adapted datasets; web_search searches the
              public web; code_execution runs in an owner-scoped, network-blocked sandbox.
              With `model: stack/<slug>`, omitted tools means the stack's configured tools
              (none when tool_choice is "none"), and an empty array means no tools; requested
              hosted MCP labels must be enabled on the stack, and file_search uses the stack
              dataset scope when dataset_ids is omitted. connector_id MCP tools are not
              supported.

          max_tool_calls: Maximum number of first-party and MCP tool calls to run for this response. Once
              reached, the model is asked to answer without calling more tools.

          store: Whether Adaption should retain this response for later use with
              previous_response_id. Adaption defaults to false, unlike OpenAI, so retention
              requires explicitly setting store to true. A stored response is kept for 30 days
              from its creation, then deleted. When an ancestor was deleted,
              previous_response_id still works, but the replayed history starts at the oldest
              response still stored. To keep the full context, resend it with
              previous_response_id set to null.

          previous_response_id: A previously stored response whose input and output should precede this turn.

          background: Background execution is incompatible with the hosted-tool loop. Only false is
              accepted.

          tool_choice: How the model may use the attached tools. Omitted or `auto`, the model decides
              whether and how to call them. `none` forbids tools entirely. Naming a function
              demands that call: use `{ "type": "function", "name": "file_search" }` when an
              answer must be grounded in the attached datasets, or name `code_execution` when
              execution is required. The response fails if the model omits a demanded call.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model"], ["model", "stream"])
    async def create(
        self,
        *,
        x_organization_id: str | Omit = omit,
        traceparent: str | Omit = omit,
        model: str,
        input: Union[str, Iterable[response_create_params.InputUnionMember1]] | Omit = omit,
        instructions: str | Omit = omit,
        agentic_memory: bool | Omit = omit,
        self_improvement: bool | Omit = omit,
        max_output_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        stream: Literal[False] | Literal[True] | Omit = omit,
        tools: Iterable[response_create_params.Tool] | Omit = omit,
        max_tool_calls: int | Omit = omit,
        store: bool | Omit = omit,
        previous_response_id: str | Omit = omit,
        background: bool | Omit = omit,
        tool_choice: response_create_params.ToolChoice | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response | AsyncStream[ResponseStreamEvent]:
        extra_headers = {
            **strip_not_given(
                {
                    "X-Organization-Id": x_organization_id,
                    "traceparent": traceparent,
                }
            ),
            **(extra_headers or {}),
        }
        return await self._post(
            "/api/v1/responses",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "input": input,
                    "instructions": instructions,
                    "agentic_memory": agentic_memory,
                    "self_improvement": self_improvement,
                    "max_output_tokens": max_output_tokens,
                    "temperature": temperature,
                    "stream": stream,
                    "tools": tools,
                    "max_tool_calls": max_tool_calls,
                    "store": store,
                    "previous_response_id": previous_response_id,
                    "background": background,
                    "tool_choice": tool_choice,
                },
                response_create_params.ResponseCreateParamsStreaming
                if stream
                else response_create_params.ResponseCreateParamsNonStreaming,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Response,
            stream=stream or False,
            stream_cls=AsyncStream[ResponseStreamEvent],
        )

    async def retrieve(
        self,
        response_id: str,
        *,
        x_organization_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Response:
        """
        Retrieves a tenant-scoped stored Responses API response.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not response_id:
            raise ValueError(f"Expected a non-empty value for `response_id` but received {response_id!r}")
        extra_headers = {**strip_not_given({"X-Organization-Id": x_organization_id}), **(extra_headers or {})}
        return await self._get(
            path_template("/api/v1/responses/{response_id}", response_id=response_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Response,
        )

    async def delete(
        self,
        response_id: str,
        *,
        x_organization_id: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ResponseDeleteResponse:
        """Deletes a stored response and its input and output items.

        Responses that chain
        from it stay retrievable. A create request whose `previous_response_id` chain
        passes through the deleted response still works, but the replayed history starts
        after the deleted response. A response that is still in progress is not stored
        yet and returns 404.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not response_id:
            raise ValueError(f"Expected a non-empty value for `response_id` but received {response_id!r}")
        extra_headers = {**strip_not_given({"X-Organization-Id": x_organization_id}), **(extra_headers or {})}
        return await self._delete(
            path_template("/api/v1/responses/{response_id}", response_id=response_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ResponseDeleteResponse,
        )


class ResponsesResourceWithRawResponse:
    def __init__(self, responses: ResponsesResource) -> None:
        self._responses = responses

        self.create = to_raw_response_wrapper(
            responses.create,
        )
        self.retrieve = to_raw_response_wrapper(
            responses.retrieve,
        )
        self.delete = to_raw_response_wrapper(
            responses.delete,
        )

    @cached_property
    def input_items(self) -> InputItemsResourceWithRawResponse:
        return InputItemsResourceWithRawResponse(self._responses.input_items)


class AsyncResponsesResourceWithRawResponse:
    def __init__(self, responses: AsyncResponsesResource) -> None:
        self._responses = responses

        self.create = async_to_raw_response_wrapper(
            responses.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            responses.retrieve,
        )
        self.delete = async_to_raw_response_wrapper(
            responses.delete,
        )

    @cached_property
    def input_items(self) -> AsyncInputItemsResourceWithRawResponse:
        return AsyncInputItemsResourceWithRawResponse(self._responses.input_items)


class ResponsesResourceWithStreamingResponse:
    def __init__(self, responses: ResponsesResource) -> None:
        self._responses = responses

        self.create = to_streamed_response_wrapper(
            responses.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            responses.retrieve,
        )
        self.delete = to_streamed_response_wrapper(
            responses.delete,
        )

    @cached_property
    def input_items(self) -> InputItemsResourceWithStreamingResponse:
        return InputItemsResourceWithStreamingResponse(self._responses.input_items)


class AsyncResponsesResourceWithStreamingResponse:
    def __init__(self, responses: AsyncResponsesResource) -> None:
        self._responses = responses

        self.create = async_to_streamed_response_wrapper(
            responses.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            responses.retrieve,
        )
        self.delete = async_to_streamed_response_wrapper(
            responses.delete,
        )

    @cached_property
    def input_items(self) -> AsyncInputItemsResourceWithStreamingResponse:
        return AsyncInputItemsResourceWithStreamingResponse(self._responses.input_items)
