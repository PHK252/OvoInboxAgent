# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

__all__ = ["DatasetLocalizeParams", "Pair"]


class DatasetLocalizeParams(TypedDict, total=False):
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

    pairs: Required[Iterable[Pair]]
    """Target country/language pairs.

    Each sampled row gains one row localized to each pair — translated into the
    language and adapted to that country’s conventions. Unsupported combinations are
    rejected.
    """


class Pair(TypedDict, total=False):
    country: Required[str]
    """ISO 3166-1 alpha-2 country code."""

    language: Required[str]
    """Language code, as ISO 639-1 — optionally with a script subtag.

    Supported pairs include codes that are not two letters (`zh-Hant` for Taiwan,
    `yue` for Hong Kong), so the length is not pinned at two here. Membership is
    decided against the supported-pair list, which names an unsupported entry in its
    own 400.
    """
