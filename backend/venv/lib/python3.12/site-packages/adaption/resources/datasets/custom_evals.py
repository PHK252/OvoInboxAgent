# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.datasets import custom_eval_create_params
from ...types.datasets.custom_eval import CustomEval
from ...types.datasets.custom_eval_list_response import CustomEvalListResponse

__all__ = ["CustomEvalsResource", "AsyncCustomEvalsResource"]


class CustomEvalsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CustomEvalsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return CustomEvalsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CustomEvalsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return CustomEvalsResourceWithStreamingResponse(self)

    def create(
        self,
        dataset_id: str,
        *,
        judge_prompt: str,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomEval:
        """
        Start a custom-rubric evaluation for an adapted dataset

        Args:
          judge_prompt: The judge rubric. Scored per sample against the original and adapted pairs.

          name: Optional label so a history of rubrics stays legible.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        return self._post(
            path_template("/api/v1/datasets/{dataset_id}/custom-evals", dataset_id=dataset_id),
            body=maybe_transform(
                {
                    "judge_prompt": judge_prompt,
                    "name": name,
                },
                custom_eval_create_params.CustomEvalCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomEval,
        )

    def list(
        self,
        dataset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomEvalListResponse:
        """
        List custom-rubric evaluations for a dataset, newest first

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        return self._get(
            path_template("/api/v1/datasets/{dataset_id}/custom-evals", dataset_id=dataset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomEvalListResponse,
        )

    def get(
        self,
        custom_eval_id: str,
        *,
        dataset_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomEval:
        """
        Get a single custom-rubric evaluation

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        if not custom_eval_id:
            raise ValueError(f"Expected a non-empty value for `custom_eval_id` but received {custom_eval_id!r}")
        return self._get(
            path_template(
                "/api/v1/datasets/{dataset_id}/custom-evals/{custom_eval_id}",
                dataset_id=dataset_id,
                custom_eval_id=custom_eval_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomEval,
        )


class AsyncCustomEvalsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCustomEvalsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCustomEvalsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCustomEvalsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return AsyncCustomEvalsResourceWithStreamingResponse(self)

    async def create(
        self,
        dataset_id: str,
        *,
        judge_prompt: str,
        name: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomEval:
        """
        Start a custom-rubric evaluation for an adapted dataset

        Args:
          judge_prompt: The judge rubric. Scored per sample against the original and adapted pairs.

          name: Optional label so a history of rubrics stays legible.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        return await self._post(
            path_template("/api/v1/datasets/{dataset_id}/custom-evals", dataset_id=dataset_id),
            body=await async_maybe_transform(
                {
                    "judge_prompt": judge_prompt,
                    "name": name,
                },
                custom_eval_create_params.CustomEvalCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomEval,
        )

    async def list(
        self,
        dataset_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomEvalListResponse:
        """
        List custom-rubric evaluations for a dataset, newest first

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        return await self._get(
            path_template("/api/v1/datasets/{dataset_id}/custom-evals", dataset_id=dataset_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomEvalListResponse,
        )

    async def get(
        self,
        custom_eval_id: str,
        *,
        dataset_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CustomEval:
        """
        Get a single custom-rubric evaluation

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        if not custom_eval_id:
            raise ValueError(f"Expected a non-empty value for `custom_eval_id` but received {custom_eval_id!r}")
        return await self._get(
            path_template(
                "/api/v1/datasets/{dataset_id}/custom-evals/{custom_eval_id}",
                dataset_id=dataset_id,
                custom_eval_id=custom_eval_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CustomEval,
        )


class CustomEvalsResourceWithRawResponse:
    def __init__(self, custom_evals: CustomEvalsResource) -> None:
        self._custom_evals = custom_evals

        self.create = to_raw_response_wrapper(
            custom_evals.create,
        )
        self.list = to_raw_response_wrapper(
            custom_evals.list,
        )
        self.get = to_raw_response_wrapper(
            custom_evals.get,
        )


class AsyncCustomEvalsResourceWithRawResponse:
    def __init__(self, custom_evals: AsyncCustomEvalsResource) -> None:
        self._custom_evals = custom_evals

        self.create = async_to_raw_response_wrapper(
            custom_evals.create,
        )
        self.list = async_to_raw_response_wrapper(
            custom_evals.list,
        )
        self.get = async_to_raw_response_wrapper(
            custom_evals.get,
        )


class CustomEvalsResourceWithStreamingResponse:
    def __init__(self, custom_evals: CustomEvalsResource) -> None:
        self._custom_evals = custom_evals

        self.create = to_streamed_response_wrapper(
            custom_evals.create,
        )
        self.list = to_streamed_response_wrapper(
            custom_evals.list,
        )
        self.get = to_streamed_response_wrapper(
            custom_evals.get,
        )


class AsyncCustomEvalsResourceWithStreamingResponse:
    def __init__(self, custom_evals: AsyncCustomEvalsResource) -> None:
        self._custom_evals = custom_evals

        self.create = async_to_streamed_response_wrapper(
            custom_evals.create,
        )
        self.list = async_to_streamed_response_wrapper(
            custom_evals.list,
        )
        self.get = async_to_streamed_response_wrapper(
            custom_evals.get,
        )
