# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import typing_extensions

import httpx

from .._types import Body, Query, Headers, NotGiven, not_given
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.training_model_list_response import TrainingModelListResponse

__all__ = ["TrainingModelsResource", "AsyncTrainingModelsResource"]


class TrainingModelsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TrainingModelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return TrainingModelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TrainingModelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return TrainingModelsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TrainingModelListResponse:
        """
        Deprecated alias of `GET /autoscientist/models`, kept for existing clients.
        Returns the set of base models that can be used as the `model` field when
        creating a training job. Use `GET /autoscientist/models` in new code.
        """
        return self._get(
            "/api/v1/training-models",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TrainingModelListResponse,
        )


class AsyncTrainingModelsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTrainingModelsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTrainingModelsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTrainingModelsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return AsyncTrainingModelsResourceWithStreamingResponse(self)

    @typing_extensions.deprecated("deprecated")
    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TrainingModelListResponse:
        """
        Deprecated alias of `GET /autoscientist/models`, kept for existing clients.
        Returns the set of base models that can be used as the `model` field when
        creating a training job. Use `GET /autoscientist/models` in new code.
        """
        return await self._get(
            "/api/v1/training-models",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TrainingModelListResponse,
        )


class TrainingModelsResourceWithRawResponse:
    def __init__(self, training_models: TrainingModelsResource) -> None:
        self._training_models = training_models

        self.list = (  # pyright: ignore[reportDeprecated]
            to_raw_response_wrapper(
                training_models.list,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncTrainingModelsResourceWithRawResponse:
    def __init__(self, training_models: AsyncTrainingModelsResource) -> None:
        self._training_models = training_models

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_raw_response_wrapper(
                training_models.list,  # pyright: ignore[reportDeprecated],
            )
        )


class TrainingModelsResourceWithStreamingResponse:
    def __init__(self, training_models: TrainingModelsResource) -> None:
        self._training_models = training_models

        self.list = (  # pyright: ignore[reportDeprecated]
            to_streamed_response_wrapper(
                training_models.list,  # pyright: ignore[reportDeprecated],
            )
        )


class AsyncTrainingModelsResourceWithStreamingResponse:
    def __init__(self, training_models: AsyncTrainingModelsResource) -> None:
        self._training_models = training_models

        self.list = (  # pyright: ignore[reportDeprecated]
            async_to_streamed_response_wrapper(
                training_models.list,  # pyright: ignore[reportDeprecated],
            )
        )
