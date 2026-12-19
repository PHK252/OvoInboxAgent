# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal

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
from ...types.datasets import (
    upload_complete_params,
    upload_initiate_params,
    upload_complete_batch_params,
    upload_complete_by_id_params,
    upload_initiate_batch_params,
)
from ...types.datasets.upload_complete_response import UploadCompleteResponse
from ...types.datasets.upload_initiate_response import UploadInitiateResponse
from ...types.datasets.upload_complete_batch_response import UploadCompleteBatchResponse
from ...types.datasets.upload_complete_by_id_response import UploadCompleteByIDResponse
from ...types.datasets.upload_initiate_batch_response import UploadInitiateBatchResponse

__all__ = ["UploadResource", "AsyncUploadResource"]


class UploadResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> UploadResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return UploadResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> UploadResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return UploadResourceWithStreamingResponse(self)

    def complete(
        self,
        *,
        s3_key: str,
        name: str,
        file_format: Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"],
        file_size_bytes: float,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadCompleteResponse:
        """
        Complete a dataset upload and trigger processing

        Args:
          s3_key: S3 object key returned in the pre-signed URL response from /upload/initiate

          name: Human-readable name for the dataset

          file_format: Format of the uploaded file

          file_size_bytes: Size of the uploaded file in bytes

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/datasets/upload/complete",
            body=maybe_transform(
                {
                    "s3_key": s3_key,
                    "name": name,
                    "file_format": file_format,
                    "file_size_bytes": file_size_bytes,
                },
                upload_complete_params.UploadCompleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadCompleteResponse,
        )

    def complete_batch(
        self,
        *,
        dataset_id: str,
        files: Iterable[upload_complete_batch_params.File],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadCompleteBatchResponse:
        """Any TXT files in the batch are converted to csv/jsonl.

        Batches that still
        contain documents (pdf/docx/pptx/xlsx/html, or unpacked zip contents) move to
        awaiting_preprocessing and wait for an explicit launch-preprocessing call.
        Batches with only tabular formats (csv/json/jsonl/parquet, plus any
        converted-from-TXT files) move directly to column extraction.

        Args:
          dataset_id: Dataset ID from initiate-batch

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/datasets/upload/complete-batch",
            body=maybe_transform(
                {
                    "dataset_id": dataset_id,
                    "files": files,
                },
                upload_complete_batch_params.UploadCompleteBatchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadCompleteBatchResponse,
        )

    def complete_by_id(
        self,
        dataset_id: str,
        *,
        file_size_bytes: float,
        sha256: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadCompleteByIDResponse:
        """File uploads only.

        Call after uploading bytes to the presigned URL from POST
        /datasets. Verifies the file exists in S3, then triggers the preprocessing
        pipeline. TXT files are converted to rows here. Documents (pdf, docx, pptx,
        xlsx, html, or a zip holding them) are not: the dataset then reports
        `awaiting_input` until POST /datasets/{dataset_id}/launch-preprocessing extracts
        them.

        Args:
          file_size_bytes: Size of the uploaded file in bytes (for verification)

          sha256: SHA-256 hex digest of the uploaded file (for integrity verification)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        return self._post(
            path_template("/api/v1/datasets/{dataset_id}/upload/complete", dataset_id=dataset_id),
            body=maybe_transform(
                {
                    "file_size_bytes": file_size_bytes,
                    "sha256": sha256,
                },
                upload_complete_by_id_params.UploadCompleteByIDParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadCompleteByIDResponse,
        )

    def initiate(
        self,
        *,
        name: str,
        file_format: Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadInitiateResponse:
        """
        Initiate a dataset upload

        Args:
          name: Human-readable name for the dataset

          file_format: Format of the file being uploaded

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/datasets/upload/initiate",
            body=maybe_transform(
                {
                    "name": name,
                    "file_format": file_format,
                },
                upload_initiate_params.UploadInitiateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadInitiateResponse,
        )

    def initiate_batch(
        self,
        *,
        name: str,
        files: Iterable[upload_initiate_batch_params.File],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadInitiateBatchResponse:
        """Initiate a batch upload.

        A batch must be homogeneous: either all document
        formats (pdf, docx, pptx, xlsx, html, zip) or all tabular formats (csv, json,
        jsonl, parquet). Mixed batches are rejected. TXT files are permissive and may be
        included in either kind of batch (or alone, in which case the dataset is
        tabular); their contents are converted during complete-batch.

        Args:
          name: Human-readable name for the dataset

          files: List of files to upload. A single batch must be homogeneous: either all document
              formats (pdf, docx, pptx, xlsx, html, zip) or all tabular formats (csv, json,
              jsonl, parquet). Mixing the two is rejected because the two pipelines use
              different credit models and preprocessing stages. TXT files are permissive: they
              may be included in either kind of batch (or alone, producing a tabular dataset).
              complete-batch converts TXT contents to csv/jsonl and merges them into the
              resulting dataset.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/v1/datasets/upload/initiate-batch",
            body=maybe_transform(
                {
                    "name": name,
                    "files": files,
                },
                upload_initiate_batch_params.UploadInitiateBatchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadInitiateBatchResponse,
        )


class AsyncUploadResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncUploadResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#accessing-raw-response-data-eg-headers
        """
        return AsyncUploadResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncUploadResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/adaptionlabs/adaption-python#with_streaming_response
        """
        return AsyncUploadResourceWithStreamingResponse(self)

    async def complete(
        self,
        *,
        s3_key: str,
        name: str,
        file_format: Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"],
        file_size_bytes: float,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadCompleteResponse:
        """
        Complete a dataset upload and trigger processing

        Args:
          s3_key: S3 object key returned in the pre-signed URL response from /upload/initiate

          name: Human-readable name for the dataset

          file_format: Format of the uploaded file

          file_size_bytes: Size of the uploaded file in bytes

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/datasets/upload/complete",
            body=await async_maybe_transform(
                {
                    "s3_key": s3_key,
                    "name": name,
                    "file_format": file_format,
                    "file_size_bytes": file_size_bytes,
                },
                upload_complete_params.UploadCompleteParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadCompleteResponse,
        )

    async def complete_batch(
        self,
        *,
        dataset_id: str,
        files: Iterable[upload_complete_batch_params.File],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadCompleteBatchResponse:
        """Any TXT files in the batch are converted to csv/jsonl.

        Batches that still
        contain documents (pdf/docx/pptx/xlsx/html, or unpacked zip contents) move to
        awaiting_preprocessing and wait for an explicit launch-preprocessing call.
        Batches with only tabular formats (csv/json/jsonl/parquet, plus any
        converted-from-TXT files) move directly to column extraction.

        Args:
          dataset_id: Dataset ID from initiate-batch

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/datasets/upload/complete-batch",
            body=await async_maybe_transform(
                {
                    "dataset_id": dataset_id,
                    "files": files,
                },
                upload_complete_batch_params.UploadCompleteBatchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadCompleteBatchResponse,
        )

    async def complete_by_id(
        self,
        dataset_id: str,
        *,
        file_size_bytes: float,
        sha256: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadCompleteByIDResponse:
        """File uploads only.

        Call after uploading bytes to the presigned URL from POST
        /datasets. Verifies the file exists in S3, then triggers the preprocessing
        pipeline. TXT files are converted to rows here. Documents (pdf, docx, pptx,
        xlsx, html, or a zip holding them) are not: the dataset then reports
        `awaiting_input` until POST /datasets/{dataset_id}/launch-preprocessing extracts
        them.

        Args:
          file_size_bytes: Size of the uploaded file in bytes (for verification)

          sha256: SHA-256 hex digest of the uploaded file (for integrity verification)

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not dataset_id:
            raise ValueError(f"Expected a non-empty value for `dataset_id` but received {dataset_id!r}")
        return await self._post(
            path_template("/api/v1/datasets/{dataset_id}/upload/complete", dataset_id=dataset_id),
            body=await async_maybe_transform(
                {
                    "file_size_bytes": file_size_bytes,
                    "sha256": sha256,
                },
                upload_complete_by_id_params.UploadCompleteByIDParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadCompleteByIDResponse,
        )

    async def initiate(
        self,
        *,
        name: str,
        file_format: Literal["csv", "json", "jsonl", "parquet", "pdf", "docx", "pptx", "xlsx", "html", "zip", "txt"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadInitiateResponse:
        """
        Initiate a dataset upload

        Args:
          name: Human-readable name for the dataset

          file_format: Format of the file being uploaded

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/datasets/upload/initiate",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "file_format": file_format,
                },
                upload_initiate_params.UploadInitiateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadInitiateResponse,
        )

    async def initiate_batch(
        self,
        *,
        name: str,
        files: Iterable[upload_initiate_batch_params.File],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> UploadInitiateBatchResponse:
        """Initiate a batch upload.

        A batch must be homogeneous: either all document
        formats (pdf, docx, pptx, xlsx, html, zip) or all tabular formats (csv, json,
        jsonl, parquet). Mixed batches are rejected. TXT files are permissive and may be
        included in either kind of batch (or alone, in which case the dataset is
        tabular); their contents are converted during complete-batch.

        Args:
          name: Human-readable name for the dataset

          files: List of files to upload. A single batch must be homogeneous: either all document
              formats (pdf, docx, pptx, xlsx, html, zip) or all tabular formats (csv, json,
              jsonl, parquet). Mixing the two is rejected because the two pipelines use
              different credit models and preprocessing stages. TXT files are permissive: they
              may be included in either kind of batch (or alone, producing a tabular dataset).
              complete-batch converts TXT contents to csv/jsonl and merges them into the
              resulting dataset.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/v1/datasets/upload/initiate-batch",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "files": files,
                },
                upload_initiate_batch_params.UploadInitiateBatchParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=UploadInitiateBatchResponse,
        )


class UploadResourceWithRawResponse:
    def __init__(self, upload: UploadResource) -> None:
        self._upload = upload

        self.complete = to_raw_response_wrapper(
            upload.complete,
        )
        self.complete_batch = to_raw_response_wrapper(
            upload.complete_batch,
        )
        self.complete_by_id = to_raw_response_wrapper(
            upload.complete_by_id,
        )
        self.initiate = to_raw_response_wrapper(
            upload.initiate,
        )
        self.initiate_batch = to_raw_response_wrapper(
            upload.initiate_batch,
        )


class AsyncUploadResourceWithRawResponse:
    def __init__(self, upload: AsyncUploadResource) -> None:
        self._upload = upload

        self.complete = async_to_raw_response_wrapper(
            upload.complete,
        )
        self.complete_batch = async_to_raw_response_wrapper(
            upload.complete_batch,
        )
        self.complete_by_id = async_to_raw_response_wrapper(
            upload.complete_by_id,
        )
        self.initiate = async_to_raw_response_wrapper(
            upload.initiate,
        )
        self.initiate_batch = async_to_raw_response_wrapper(
            upload.initiate_batch,
        )


class UploadResourceWithStreamingResponse:
    def __init__(self, upload: UploadResource) -> None:
        self._upload = upload

        self.complete = to_streamed_response_wrapper(
            upload.complete,
        )
        self.complete_batch = to_streamed_response_wrapper(
            upload.complete_batch,
        )
        self.complete_by_id = to_streamed_response_wrapper(
            upload.complete_by_id,
        )
        self.initiate = to_streamed_response_wrapper(
            upload.initiate,
        )
        self.initiate_batch = to_streamed_response_wrapper(
            upload.initiate_batch,
        )


class AsyncUploadResourceWithStreamingResponse:
    def __init__(self, upload: AsyncUploadResource) -> None:
        self._upload = upload

        self.complete = async_to_streamed_response_wrapper(
            upload.complete,
        )
        self.complete_batch = async_to_streamed_response_wrapper(
            upload.complete_batch,
        )
        self.complete_by_id = async_to_streamed_response_wrapper(
            upload.complete_by_id,
        )
        self.initiate = async_to_streamed_response_wrapper(
            upload.initiate,
        )
        self.initiate_batch = async_to_streamed_response_wrapper(
            upload.initiate_batch,
        )
