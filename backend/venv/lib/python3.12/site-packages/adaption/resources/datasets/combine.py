# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import httpx

from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import maybe_transform, strip_not_given, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..._base_client import make_request_options
from ...types.datasets import combine_create_params, combine_validate_params
from ...types.datasets.combine_create_response import CombineCreateResponse
from ...types.datasets.combine_validate_response import CombineValidateResponse

__all__ = ["CombineResource", "AsyncCombineResource"]


class CombineResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CombineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return CombineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CombineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return CombineResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        idempotency_key: str | Omit = omit,
        dataset_ids: SequenceNotStr[str],
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CombineCreateResponse:
        """
        Accepts an optional Idempotency-Key header to dedupe double-submits; when
        omitted, the server generates a unique key for this request. Returns the newly
        merged Dataset.

        Args:
          dataset_ids: Source Dataset IDs to combine. Must all belong to the caller’s org and be in a
              combinable state.

          name: User-supplied name for the merged Dataset. Surfaced in the dataset list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return self._post(
            "/api/v1/datasets/combine",
            body=maybe_transform(
                {
                    "dataset_ids": dataset_ids,
                    "name": name,
                },
                combine_create_params.CombineCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CombineCreateResponse,
        )

    def validate(
        self,
        *,
        dataset_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CombineValidateResponse:
        """Synchronous compatibility check.

        Returns a single `issues` array containing both
        blockers (`level: "error"`) and reconcilable concerns (`level: "warning"`).
        `compatible: false` means at least one error-level issue is present
        (cardinality, ownership, status, run_id). Warning-level entries — column-type
        mismatches, DPO sources missing ranked generations — are non-blocking; the merge
        resolves them automatically (mixed types downgrade to instruction_dataset, type
        mismatches CAST to a common type, etc.). Nothing is written.

        Args:
          dataset_ids: Source Dataset IDs to combine. Must all belong to the caller’s org and be in a
              combinable state.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/datasets/combine/validate",
            body=maybe_transform({"dataset_ids": dataset_ids}, combine_validate_params.CombineValidateParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CombineValidateResponse,
        )


class AsyncCombineResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCombineResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCombineResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCombineResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return AsyncCombineResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        idempotency_key: str | Omit = omit,
        dataset_ids: SequenceNotStr[str],
        name: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CombineCreateResponse:
        """
        Accepts an optional Idempotency-Key header to dedupe double-submits; when
        omitted, the server generates a unique key for this request. Returns the newly
        merged Dataset.

        Args:
          dataset_ids: Source Dataset IDs to combine. Must all belong to the caller’s org and be in a
              combinable state.

          name: User-supplied name for the merged Dataset. Surfaced in the dataset list.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        extra_headers = {**strip_not_given({"Idempotency-Key": idempotency_key}), **(extra_headers or {})}
        return await self._post(
            "/api/v1/datasets/combine",
            body=await async_maybe_transform(
                {
                    "dataset_ids": dataset_ids,
                    "name": name,
                },
                combine_create_params.CombineCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CombineCreateResponse,
        )

    async def validate(
        self,
        *,
        dataset_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CombineValidateResponse:
        """Synchronous compatibility check.

        Returns a single `issues` array containing both
        blockers (`level: "error"`) and reconcilable concerns (`level: "warning"`).
        `compatible: false` means at least one error-level issue is present
        (cardinality, ownership, status, run_id). Warning-level entries — column-type
        mismatches, DPO sources missing ranked generations — are non-blocking; the merge
        resolves them automatically (mixed types downgrade to instruction_dataset, type
        mismatches CAST to a common type, etc.). Nothing is written.

        Args:
          dataset_ids: Source Dataset IDs to combine. Must all belong to the caller’s org and be in a
              combinable state.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/datasets/combine/validate",
            body=await async_maybe_transform(
                {"dataset_ids": dataset_ids}, combine_validate_params.CombineValidateParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=CombineValidateResponse,
        )


class CombineResourceWithRawResponse:
    def __init__(self, combine: CombineResource) -> None:
        self._combine = combine

        self.create = to_raw_response_wrapper(
            combine.create,
        )
        self.validate = to_raw_response_wrapper(
            combine.validate,
        )


class AsyncCombineResourceWithRawResponse:
    def __init__(self, combine: AsyncCombineResource) -> None:
        self._combine = combine

        self.create = async_to_raw_response_wrapper(
            combine.create,
        )
        self.validate = async_to_raw_response_wrapper(
            combine.validate,
        )


class CombineResourceWithStreamingResponse:
    def __init__(self, combine: CombineResource) -> None:
        self._combine = combine

        self.create = to_streamed_response_wrapper(
            combine.create,
        )
        self.validate = to_streamed_response_wrapper(
            combine.validate,
        )


class AsyncCombineResourceWithStreamingResponse:
    def __init__(self, combine: AsyncCombineResource) -> None:
        self._combine = combine

        self.create = async_to_streamed_response_wrapper(
            combine.create,
        )
        self.validate = async_to_streamed_response_wrapper(
            combine.validate,
        )
