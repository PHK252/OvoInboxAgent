"""Hand-written convenience methods for the datasets resource.

This module lives under `lib/`, which Stainless code generation never touches
(see `lib/.keep`). The methods are mixed into the generated resource classes
rather than written into them.

That placement is the point. Generated methods are emitted at the END of the
resource class body — exactly where these used to sit — so every new endpoint
on this resource produced two competing insertions at the same anchor, and the
custom-code patch stopped applying. Keeping them out of the generated class
body removes that collision for good.

The public surface is unchanged: these are inherited, so `client.datasets.
upload_file(...)` resolves exactly as before. They are absent from the
`with_raw_response` / `with_streaming_response` wrappers, as they always were —
those cover generated methods only.
"""

from __future__ import annotations

import os
import math
from typing import TYPE_CHECKING, Union, Iterable, Sequence, NamedTuple, cast
from typing_extensions import Literal, deprecated

from .upload import ProcessingMode, do_upload_file, async_do_upload_file
from .._types import Omit, SequenceNotStr, omit
from .._utils import is_given
from .polling import (
    DATASET_TERMINAL_STATUSES,
    EVALUATION_TERMINAL_STATUSES,
    poll_until_terminal,
    async_poll_until_terminal,
)
from ..types.dataset_create_params import SourceColumnMapping
from ..types.dataset_create_response import DatasetCreateResponse
from ..types.dataset_localize_params import Pair
from ..types.dataset_augment_response import DatasetAugmentResponse
from ..types.dataset_localize_response import DatasetLocalizeResponse
from ..types.dataset_translate_response import DatasetTranslateResponse
from ..types.dataset_get_status_response import DatasetGetStatusResponse
from ..types.dataset_get_evaluation_response import DatasetGetEvaluationResponse
from ..types.datasets.upload_complete_by_id_response import UploadCompleteByIDResponse

if TYPE_CHECKING:
    from ..resources.datasets.datasets import DatasetsResource, AsyncDatasetsResource

__all__ = ["DatasetsHelpersMixin", "AsyncDatasetsHelpersMixin"]

TrainingType = Literal["instruction_dataset", "preference_pairs"]
# Written as `Union` and not `|`: this is an executed assignment, not an
# annotation, and the SDK still supports Python 3.9.
ExpandResponse = Union[DatasetAugmentResponse, DatasetTranslateResponse, DatasetLocalizeResponse]

# Mirror the range the API accepts for `sample_rate`. Checking here does not
# replace that validation; it turns a 400 into a message that names the row
# counts the caller can choose between.
MIN_SAMPLE_RATE = 0.01
MAX_SAMPLE_RATE = 1.0


class _TranslatePlan(NamedTuple):
    """An expansion into other languages."""

    rows: int
    languages: list[str]


class _LocalizePlan(NamedTuple):
    """An expansion into country and language pairs."""

    rows: int
    pairs: list[Pair]


def _expand_plan(
    *,
    rows: int | None,
    languages: SequenceNotStr[str] | None,
    pairs: Iterable[Pair] | None,
    training_type: TrainingType | Omit,
) -> _TranslatePlan | _LocalizePlan | None:
    """Decide which call `expand` makes, and reject combinations that have no meaning.

    Returns None when the caller named no targets, which means the dataset
    grows by retrieval rather than by translation or localization.
    """
    if languages is not None and pairs is not None:
        raise ValueError("pass either languages or pairs, not both")
    if languages is None and pairs is None:
        return None
    if is_given(training_type):
        raise ValueError("training_type applies to retrieval only, so it cannot go with languages or pairs")
    if rows is None:
        raise ValueError("rows is required when languages or pairs is given")

    if languages is not None:
        named = list(languages)
        if not named:
            raise ValueError("languages must name at least one language")
        return _TranslatePlan(rows=rows, languages=named)

    # `pairs` is an iterable, so read it once and keep the result. Counting it
    # and then sending it would otherwise send an exhausted generator.
    listed = list(pairs or [])
    if not listed:
        raise ValueError("pairs must name at least one country and language pair")
    return _LocalizePlan(rows=rows, pairs=listed)


def _require_row_count(row_count: int | None) -> int:
    """Read the row count a sample rate needs, or say why it is not there yet."""
    if row_count is None:
        raise ValueError("dataset has no row count yet; wait until it is ready")
    if row_count <= 0:
        raise ValueError("dataset has no rows to expand")
    return row_count


def _sample_rate_for(rows: int, row_count: int, targets: int) -> float:
    """Fraction of a dataset to expand so that `rows` new rows come back.

    Every sampled row gains one new row per target, so the whole dataset would
    produce `row_count * targets` new rows. The rate is the share of that.
    """
    reachable = row_count * targets
    sample_rate = rows / reachable
    if sample_rate > MAX_SAMPLE_RATE:
        raise ValueError(f"rows={rows} is more than this dataset can add; the most is {reachable}")
    if sample_rate < MIN_SAMPLE_RATE:
        minimum = math.ceil(reachable * MIN_SAMPLE_RATE)
        raise ValueError(f"rows={rows} is fewer than this dataset can add; the fewest is {minimum}")
    return sample_rate


class DatasetsHelpersMixin:
    @property
    def _resource(self) -> DatasetsResource:
        """This mixin seen as the generated resource it is mixed into.

        NOTE: annotating `self` as `DatasetsResource` is rejected, because that
        class is a subtype of this mixin and not a supertype of it. This
        accessor gives the helpers below the generated method signatures
        without restating any of them. It holds because the mixin is only ever
        used as a base of `DatasetsResource`. If a second class ever inherits
        it, give that class its own mixin instead of widening this type.
        """
        return cast("DatasetsResource", self)

    def upload_file(
        self,
        path: str | os.PathLike[str],
        *,
        name: str | None = None,
        processing_mode: ProcessingMode | None = None,
        column_mapping: SourceColumnMapping | None = None,
    ) -> UploadCompleteByIDResponse:
        """Upload a local file as a new dataset.

        Handles the full flow: create dataset -> PUT file to S3 -> complete upload.

        Args:
            path: Local file path. Must be .csv, .json, .jsonl, .parquet,
                .pdf, .docx, .pptx, .xlsx, .html, .zip, or .txt. Text is
                not extracted here: a document (or an archive of them)
                reports `awaiting_input` until preprocessing is launched on
                the server, and only then can it be adapted.
            name: Dataset name. Defaults to filename without extension.
            processing_mode: `adapt` (default) runs the file through the
                adaptation pipeline. `raw` materializes it straight to a
                trainable dataset and requires `column_mapping` and a
                tabular file (.csv, .json, .jsonl, or .parquet).
            column_mapping: Which columns to canonicalize as prompt and
                completion. Required when `processing_mode` is `raw`.
        """
        resource = self._resource
        return do_upload_file(
            resource,
            resource.upload,
            path,
            name=name,
            processing_mode=processing_mode,
            column_mapping=column_mapping,
        )

    @deprecated(
        "`create_from_huggingface` is deprecated and will be removed in a future release. "
        'Call `create(source={"url": ..., "files": ...})` instead — the provider is '
        "inferred from the URL host."
    )
    def create_from_huggingface(
        self,
        *,
        url: str,
        files: Sequence[str],
    ) -> DatasetCreateResponse:
        """Create a dataset by importing from HuggingFace.

        .. deprecated::
            Use :meth:`create` with ``source={"url": ..., "files": ...}``.
            The provider is inferred from the URL host.

        Args:
            url: HuggingFace dataset repository URL.
            files: File paths within the repository to import.
        """
        return self._resource.create(source={"url": url, "files": list(files)})

    @deprecated(
        "`create_from_kaggle` is deprecated and will be removed in a future release. "
        'Call `create(source={"url": ..., "files": ...})` instead — the provider is '
        "inferred from the URL host."
    )
    def create_from_kaggle(
        self,
        *,
        url: str,
        files: Sequence[str],
    ) -> DatasetCreateResponse:
        """Create a dataset by importing from Kaggle.

        .. deprecated::
            Use :meth:`create` with ``source={"url": ..., "files": ...}``.
            The provider is inferred from the URL host.

        Args:
            url: Kaggle dataset URL.
            files: File paths within the dataset to import.
        """
        return self._resource.create(source={"url": url, "files": list(files)})

    def wait_for_completion(
        self,
        dataset_id: str,
        *,
        initial_interval: float = 2.0,
        max_interval: float = 30.0,
        backoff_factor: float = 2.0,
        timeout: float = 3600.0,
    ) -> DatasetGetStatusResponse:
        """Poll dataset status until succeeded, failed or awaiting_input.

        `awaiting_input` means the dataset is waiting on you: call `adapt`, or,
        for an uploaded document, launch preprocessing first and then wait again.

        Args:
            dataset_id: Dataset to poll.
            initial_interval: Starting poll interval in seconds (default 2).
            max_interval: Maximum poll interval in seconds (default 30).
            backoff_factor: Backoff multiplier (default 2).
            timeout: Maximum wait in seconds (default 3600).

        Raises:
            DatasetTimeout: If timeout is exceeded.
        """
        return poll_until_terminal(
            self._resource.get_status,
            dataset_id,
            initial_interval=initial_interval,
            max_interval=max_interval,
            backoff_factor=backoff_factor,
            timeout=timeout,
            terminal_statuses=DATASET_TERMINAL_STATUSES,
        )

    def wait_for_evaluation(
        self,
        dataset_id: str,
        *,
        initial_interval: float = 2.0,
        max_interval: float = 30.0,
        backoff_factor: float = 2.0,
        timeout: float = 3600.0,
    ) -> DatasetGetEvaluationResponse:
        """Poll dataset evaluation until succeeded, failed or skipped.

        Args:
            dataset_id: Dataset to poll.
            initial_interval: Starting poll interval in seconds (default 2).
            max_interval: Maximum poll interval in seconds (default 30).
            backoff_factor: Backoff multiplier (default 2).
            timeout: Maximum wait in seconds (default 3600).

        Raises:
            DatasetTimeout: If timeout is exceeded.
        """
        return poll_until_terminal(
            self._resource.get_evaluation,
            dataset_id,
            initial_interval=initial_interval,
            max_interval=max_interval,
            backoff_factor=backoff_factor,
            timeout=timeout,
            terminal_statuses=EVALUATION_TERMINAL_STATUSES,
        )

    def expand(
        self,
        dataset_id: str,
        *,
        rows: int | None = None,
        languages: SequenceNotStr[str] | None = None,
        pairs: Iterable[Pair] | None = None,
        training_type: TrainingType | Omit = omit,
        estimate: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
    ) -> ExpandResponse:
        """Grow a dataset, and return the new dataset that holds the result.

        The original dataset is left unchanged. Every route below is charged per
        row it adds, so pass `estimate=True` to price a call before you run it.

        With neither `languages` nor `pairs`, the dataset grows by retrieval:
        rows on the same topics are found and added. Leave `rows` unset and no
        run starts and nothing is charged: the call fails with the row count
        that would fill the dataset to the size recommended for training it,
        and what that costs. Pass that count back as `rows` to run it, or set
        `estimate=True` to receive the same quote as a normal response.

        With `languages` or `pairs`, the dataset grows by translation or by
        localization instead. Here `rows` is required, and it is the total
        number of new rows spread across every target. Ten thousand rows over
        two languages is five thousand rows per language.

        Args:
            dataset_id: Dataset to grow.
            rows: How many rows to add. Required with `languages` or `pairs`.
                Unset on the retrieval route returns the recommended count as
                an error, with nothing charged.
            languages: Language codes to translate into.
            pairs: Country and language pairs to localize into.
            training_type: Shape of the rows to retrieve. Retrieval only, so it
                cannot go with `languages` or `pairs`.
            estimate: Price the call and return the cost without running it.
            idempotency_key: Opaque key that makes a retried call safe.

        Raises:
            ValueError: If the arguments name no route, or name two, or ask for
                more or fewer rows than the dataset can add.
            BadRequestError: If `rows` is unset on the retrieval route. The
                message carries the recommended row count and its cost.
        """
        plan = _expand_plan(rows=rows, languages=languages, pairs=pairs, training_type=training_type)
        if plan is None:
            return self._resource.augment(
                dataset_id,
                domain_rows=rows if rows is not None else omit,
                training_type=training_type,
                estimate=estimate,
                idempotency_key=idempotency_key,
            )

        row_count = _require_row_count(self._resource.get(dataset_id).row_count)
        if isinstance(plan, _TranslatePlan):
            return self._resource.translate(
                dataset_id,
                sample_rate=_sample_rate_for(plan.rows, row_count, len(plan.languages)),
                languages=plan.languages,
                estimate=estimate,
                idempotency_key=idempotency_key,
            )
        return self._resource.localize(
            dataset_id,
            sample_rate=_sample_rate_for(plan.rows, row_count, len(plan.pairs)),
            pairs=plan.pairs,
            estimate=estimate,
            idempotency_key=idempotency_key,
        )


class AsyncDatasetsHelpersMixin:
    @property
    def _resource(self) -> AsyncDatasetsResource:
        """This mixin seen as the generated resource it is mixed into.

        See the sync mixin for why the narrowing lives here.
        """
        return cast("AsyncDatasetsResource", self)

    async def upload_file(
        self,
        path: str | os.PathLike[str],
        *,
        name: str | None = None,
        processing_mode: ProcessingMode | None = None,
        column_mapping: SourceColumnMapping | None = None,
    ) -> UploadCompleteByIDResponse:
        """Upload a local file as a new dataset. See sync version for full docs."""
        resource = self._resource
        return await async_do_upload_file(
            resource,
            resource.upload,
            path,
            name=name,
            processing_mode=processing_mode,
            column_mapping=column_mapping,
        )

    @deprecated(
        "`create_from_huggingface` is deprecated and will be removed in a future release. "
        'Call `create(source={"url": ..., "files": ...})` instead — the provider is '
        "inferred from the URL host."
    )
    async def create_from_huggingface(
        self,
        *,
        url: str,
        files: Sequence[str],
    ) -> DatasetCreateResponse:
        """Create a dataset by importing from HuggingFace. See sync version for full docs."""
        return await self._resource.create(source={"url": url, "files": list(files)})

    @deprecated(
        "`create_from_kaggle` is deprecated and will be removed in a future release. "
        'Call `create(source={"url": ..., "files": ...})` instead — the provider is '
        "inferred from the URL host."
    )
    async def create_from_kaggle(
        self,
        *,
        url: str,
        files: Sequence[str],
    ) -> DatasetCreateResponse:
        """Create a dataset by importing from Kaggle. See sync version for full docs."""
        return await self._resource.create(source={"url": url, "files": list(files)})

    async def wait_for_completion(
        self,
        dataset_id: str,
        *,
        initial_interval: float = 2.0,
        max_interval: float = 30.0,
        backoff_factor: float = 2.0,
        timeout: float = 3600.0,
    ) -> DatasetGetStatusResponse:
        """Poll dataset status until succeeded, failed or awaiting_input. See sync version for full docs."""
        return await async_poll_until_terminal(
            self._resource.get_status,
            dataset_id,
            initial_interval=initial_interval,
            max_interval=max_interval,
            backoff_factor=backoff_factor,
            timeout=timeout,
            terminal_statuses=DATASET_TERMINAL_STATUSES,
        )

    async def wait_for_evaluation(
        self,
        dataset_id: str,
        *,
        initial_interval: float = 2.0,
        max_interval: float = 30.0,
        backoff_factor: float = 2.0,
        timeout: float = 3600.0,
    ) -> DatasetGetEvaluationResponse:
        """Poll dataset evaluation until succeeded, failed or skipped. See sync version for full docs."""
        return await async_poll_until_terminal(
            self._resource.get_evaluation,
            dataset_id,
            initial_interval=initial_interval,
            max_interval=max_interval,
            backoff_factor=backoff_factor,
            timeout=timeout,
            terminal_statuses=EVALUATION_TERMINAL_STATUSES,
        )

    async def expand(
        self,
        dataset_id: str,
        *,
        rows: int | None = None,
        languages: SequenceNotStr[str] | None = None,
        pairs: Iterable[Pair] | None = None,
        training_type: TrainingType | Omit = omit,
        estimate: bool | Omit = omit,
        idempotency_key: str | Omit = omit,
    ) -> ExpandResponse:
        """Grow a dataset, and return the new dataset that holds the result. See sync version for full docs."""
        plan = _expand_plan(rows=rows, languages=languages, pairs=pairs, training_type=training_type)
        if plan is None:
            return await self._resource.augment(
                dataset_id,
                domain_rows=rows if rows is not None else omit,
                training_type=training_type,
                estimate=estimate,
                idempotency_key=idempotency_key,
            )

        row_count = _require_row_count((await self._resource.get(dataset_id)).row_count)
        if isinstance(plan, _TranslatePlan):
            return await self._resource.translate(
                dataset_id,
                sample_rate=_sample_rate_for(plan.rows, row_count, len(plan.languages)),
                languages=plan.languages,
                estimate=estimate,
                idempotency_key=idempotency_key,
            )
        return await self._resource.localize(
            dataset_id,
            sample_rate=_sample_rate_for(plan.rows, row_count, len(plan.pairs)),
            pairs=plan.pairs,
            estimate=estimate,
            idempotency_key=idempotency_key,
        )
