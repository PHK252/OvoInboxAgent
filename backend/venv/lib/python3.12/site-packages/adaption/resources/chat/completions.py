# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Literal, overload

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import required_args, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._streaming import Stream, AsyncStream
from ...types.chat import completion_create_params
from ..._base_client import make_request_options
from ...types.chat.chat_completion import ChatCompletion
from ...types.chat.chat_completion_chunk import ChatCompletionChunk

__all__ = ["CompletionsResource", "AsyncCompletionsResource"]


class CompletionsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CompletionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return CompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CompletionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return CompletionsResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: Literal[False] | Omit = omit,
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChatCompletion:
        """OpenAI-compatible Chat Completions.

        Supports streaming, function tools,
        structured output, and image and file input.

        Args:
          model: A model id from `GET /models`.

          tool_choice: Requires `tools`. A named function must be one of `tools`.

          reasoning_effort: How much the model reasons before answering. Levels vary by model; `max` is
              beyond OpenAI's set and is supported by GLM and DeepSeek V4.

          stream: Stream the reply as server-sent events.

          stream_options: Requires `stream: true`.

          max_tokens: Do not send together with `max_completion_tokens`.

          max_completion_tokens: Output token limit, reasoning included. Do not send together with `max_tokens`.

          metadata: Up to 16 string pairs (keys up to 64 characters). Kept with a stored completion;
              never sent to the model provider.

          user: Accepted for OpenAI compatibility; not sent to the model provider.

          safety_identifier: Accepted for OpenAI compatibility; not sent to the model provider.

          store: Keep the completion so it can be retrieved later.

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
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: Literal[True],
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Stream[ChatCompletionChunk]:
        """OpenAI-compatible Chat Completions.

        Supports streaming, function tools,
        structured output, and image and file input.

        Args:
          model: A model id from `GET /models`.

          tool_choice: Requires `tools`. A named function must be one of `tools`.

          reasoning_effort: How much the model reasons before answering. Levels vary by model; `max` is
              beyond OpenAI's set and is supported by GLM and DeepSeek V4.

          stream: Stream the reply as server-sent events.

          stream_options: Requires `stream: true`.

          max_tokens: Do not send together with `max_completion_tokens`.

          max_completion_tokens: Output token limit, reasoning included. Do not send together with `max_tokens`.

          metadata: Up to 16 string pairs (keys up to 64 characters). Kept with a stored completion;
              never sent to the model provider.

          user: Accepted for OpenAI compatibility; not sent to the model provider.

          safety_identifier: Accepted for OpenAI compatibility; not sent to the model provider.

          store: Keep the completion so it can be retrieved later.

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
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: bool,
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChatCompletion | Stream[ChatCompletionChunk]:
        """OpenAI-compatible Chat Completions.

        Supports streaming, function tools,
        structured output, and image and file input.

        Args:
          model: A model id from `GET /models`.

          tool_choice: Requires `tools`. A named function must be one of `tools`.

          reasoning_effort: How much the model reasons before answering. Levels vary by model; `max` is
              beyond OpenAI's set and is supported by GLM and DeepSeek V4.

          stream: Stream the reply as server-sent events.

          stream_options: Requires `stream: true`.

          max_tokens: Do not send together with `max_completion_tokens`.

          max_completion_tokens: Output token limit, reasoning included. Do not send together with `max_tokens`.

          metadata: Up to 16 string pairs (keys up to 64 characters). Kept with a stored completion;
              never sent to the model provider.

          user: Accepted for OpenAI compatibility; not sent to the model provider.

          safety_identifier: Accepted for OpenAI compatibility; not sent to the model provider.

          store: Keep the completion so it can be retrieved later.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model", "messages"], ["model", "messages", "stream"])
    def create(
        self,
        *,
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: Literal[False] | Literal[True] | Omit = omit,
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChatCompletion | Stream[ChatCompletionChunk]:
        return self._post(
            "/api/v1/chat/completions",
            body=maybe_transform(
                {
                    "model": model,
                    "messages": messages,
                    "tools": tools,
                    "tool_choice": tool_choice,
                    "parallel_tool_calls": parallel_tool_calls,
                    "response_format": response_format,
                    "reasoning_effort": reasoning_effort,
                    "stream": stream,
                    "stream_options": stream_options,
                    "max_tokens": max_tokens,
                    "max_completion_tokens": max_completion_tokens,
                    "temperature": temperature,
                    "top_p": top_p,
                    "frequency_penalty": frequency_penalty,
                    "presence_penalty": presence_penalty,
                    "seed": seed,
                    "stop": stop,
                    "metadata": metadata,
                    "user": user,
                    "safety_identifier": safety_identifier,
                    "store": store,
                },
                completion_create_params.CompletionCreateParamsStreaming
                if stream
                else completion_create_params.CompletionCreateParamsNonStreaming,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChatCompletion,
            stream=stream or False,
            stream_cls=Stream[ChatCompletionChunk],
        )


class AsyncCompletionsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCompletionsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCompletionsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCompletionsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return AsyncCompletionsResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: Literal[False] | Omit = omit,
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChatCompletion:
        """OpenAI-compatible Chat Completions.

        Supports streaming, function tools,
        structured output, and image and file input.

        Args:
          model: A model id from `GET /models`.

          tool_choice: Requires `tools`. A named function must be one of `tools`.

          reasoning_effort: How much the model reasons before answering. Levels vary by model; `max` is
              beyond OpenAI's set and is supported by GLM and DeepSeek V4.

          stream: Stream the reply as server-sent events.

          stream_options: Requires `stream: true`.

          max_tokens: Do not send together with `max_completion_tokens`.

          max_completion_tokens: Output token limit, reasoning included. Do not send together with `max_tokens`.

          metadata: Up to 16 string pairs (keys up to 64 characters). Kept with a stored completion;
              never sent to the model provider.

          user: Accepted for OpenAI compatibility; not sent to the model provider.

          safety_identifier: Accepted for OpenAI compatibility; not sent to the model provider.

          store: Keep the completion so it can be retrieved later.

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
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: Literal[True],
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncStream[ChatCompletionChunk]:
        """OpenAI-compatible Chat Completions.

        Supports streaming, function tools,
        structured output, and image and file input.

        Args:
          model: A model id from `GET /models`.

          tool_choice: Requires `tools`. A named function must be one of `tools`.

          reasoning_effort: How much the model reasons before answering. Levels vary by model; `max` is
              beyond OpenAI's set and is supported by GLM and DeepSeek V4.

          stream: Stream the reply as server-sent events.

          stream_options: Requires `stream: true`.

          max_tokens: Do not send together with `max_completion_tokens`.

          max_completion_tokens: Output token limit, reasoning included. Do not send together with `max_tokens`.

          metadata: Up to 16 string pairs (keys up to 64 characters). Kept with a stored completion;
              never sent to the model provider.

          user: Accepted for OpenAI compatibility; not sent to the model provider.

          safety_identifier: Accepted for OpenAI compatibility; not sent to the model provider.

          store: Keep the completion so it can be retrieved later.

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
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: bool,
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChatCompletion | AsyncStream[ChatCompletionChunk]:
        """OpenAI-compatible Chat Completions.

        Supports streaming, function tools,
        structured output, and image and file input.

        Args:
          model: A model id from `GET /models`.

          tool_choice: Requires `tools`. A named function must be one of `tools`.

          reasoning_effort: How much the model reasons before answering. Levels vary by model; `max` is
              beyond OpenAI's set and is supported by GLM and DeepSeek V4.

          stream: Stream the reply as server-sent events.

          stream_options: Requires `stream: true`.

          max_tokens: Do not send together with `max_completion_tokens`.

          max_completion_tokens: Output token limit, reasoning included. Do not send together with `max_tokens`.

          metadata: Up to 16 string pairs (keys up to 64 characters). Kept with a stored completion;
              never sent to the model provider.

          user: Accepted for OpenAI compatibility; not sent to the model provider.

          safety_identifier: Accepted for OpenAI compatibility; not sent to the model provider.

          store: Keep the completion so it can be retrieved later.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model", "messages"], ["model", "messages", "stream"])
    async def create(
        self,
        *,
        model: str,
        messages: Iterable[completion_create_params.Message],
        tools: Iterable[completion_create_params.Tool] | Omit = omit,
        tool_choice: completion_create_params.ToolChoice | Omit = omit,
        parallel_tool_calls: bool | Omit = omit,
        response_format: completion_create_params.ResponseFormat | Omit = omit,
        reasoning_effort: Literal["none", "minimal", "low", "medium", "high", "xhigh", "max"] | Omit = omit,
        stream: Literal[False] | Literal[True] | Omit = omit,
        stream_options: completion_create_params.StreamOptions | Omit = omit,
        max_tokens: int | Omit = omit,
        max_completion_tokens: int | Omit = omit,
        temperature: float | Omit = omit,
        top_p: float | Omit = omit,
        frequency_penalty: float | Omit = omit,
        presence_penalty: float | Omit = omit,
        seed: int | Omit = omit,
        stop: Union[str, SequenceNotStr[str]] | Omit = omit,
        metadata: Dict[str, str] | Omit = omit,
        user: str | Omit = omit,
        safety_identifier: str | Omit = omit,
        store: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ChatCompletion | AsyncStream[ChatCompletionChunk]:
        return await self._post(
            "/api/v1/chat/completions",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "messages": messages,
                    "tools": tools,
                    "tool_choice": tool_choice,
                    "parallel_tool_calls": parallel_tool_calls,
                    "response_format": response_format,
                    "reasoning_effort": reasoning_effort,
                    "stream": stream,
                    "stream_options": stream_options,
                    "max_tokens": max_tokens,
                    "max_completion_tokens": max_completion_tokens,
                    "temperature": temperature,
                    "top_p": top_p,
                    "frequency_penalty": frequency_penalty,
                    "presence_penalty": presence_penalty,
                    "seed": seed,
                    "stop": stop,
                    "metadata": metadata,
                    "user": user,
                    "safety_identifier": safety_identifier,
                    "store": store,
                },
                completion_create_params.CompletionCreateParamsStreaming
                if stream
                else completion_create_params.CompletionCreateParamsNonStreaming,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=ChatCompletion,
            stream=stream or False,
            stream_cls=AsyncStream[ChatCompletionChunk],
        )


class CompletionsResourceWithRawResponse:
    def __init__(self, completions: CompletionsResource) -> None:
        self._completions = completions

        self.create = to_raw_response_wrapper(
            completions.create,
        )


class AsyncCompletionsResourceWithRawResponse:
    def __init__(self, completions: AsyncCompletionsResource) -> None:
        self._completions = completions

        self.create = async_to_raw_response_wrapper(
            completions.create,
        )


class CompletionsResourceWithStreamingResponse:
    def __init__(self, completions: CompletionsResource) -> None:
        self._completions = completions

        self.create = to_streamed_response_wrapper(
            completions.create,
        )


class AsyncCompletionsResourceWithStreamingResponse:
    def __init__(self, completions: AsyncCompletionsResource) -> None:
        self._completions = completions

        self.create = async_to_streamed_response_wrapper(
            completions.create,
        )
