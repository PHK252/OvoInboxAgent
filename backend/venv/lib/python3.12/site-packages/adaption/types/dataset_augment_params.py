# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, TypedDict

__all__ = ["DatasetAugmentParams"]


class DatasetAugmentParams(TypedDict, total=False):
    domain_rows: float
    """How many additional rows to retrieve from topics matching this dataset.

    Omit domain_rows and general_rows to receive the recommended fill and its cost
    as a quote; a run needs a count, or fill_to_recommended=true.
    """

    general_rows: float
    """How many additional rows to retrieve from other topics, to broaden the dataset.

    Omit domain_rows and general_rows to receive the recommended fill and its cost
    as a quote; a run needs a count, or fill_to_recommended=true.
    """

    similar_rows: float
    """How many new rows to generate in the style of this dataset.

    A sample of its rows is analysed for topic, language and prompt/completion
    conventions, and new rows are generated to match. Combines with domain_rows and
    general_rows in one run, and is never filled from the recommendation. Naming it
    makes the request explicit rather than a quote. Defaults to 0.
    """

    fill_to_recommended: bool
    """
    When true, fills every count you leave out (domain_rows, general_rows) with its
    recommended value; a count you name is used as given. Omit every count
    (including similar_rows) and leave this false to receive the recommended fill as
    a quote instead.
    """

    training_type: Literal["instruction_dataset", "preference_pairs"]
    """Shape of the rows to retrieve.

    `instruction_dataset` (default) retrieves prompt/completion pairs for SFT;
    `preference_pairs` retrieves chosen/rejected pairs for DPO.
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
