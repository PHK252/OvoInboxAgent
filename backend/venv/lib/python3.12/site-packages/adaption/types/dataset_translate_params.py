# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["DatasetTranslateParams"]


class DatasetTranslateParams(TypedDict, total=False):
    sample_rate: Required[float]
    """Fraction of this dataset’s rows to expand, per target.

    At 0.25 with two targets, a 1,000-row dataset gains 500 rows and the new dataset
    holds 1,500.
    """

    estimate: bool
    """
    When true, validates the request and returns the estimated credit cost without
    starting a run or creating a dataset.
    """

    idempotency_key: str
    """Opaque key that makes a retried request safe.

    A second request carrying the same key returns the dataset the first one created
    instead of starting and charging for a second run.
    """

    languages: Required[SequenceNotStr[str]]
    """Target languages, as ISO 639-1 codes.

    Each sampled row gains one translated row per language. Unsupported codes are
    rejected with a sample of the supported ones.
    """
