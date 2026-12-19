# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["AutoscientistRecommendHyperparamsParams"]


class AutoscientistRecommendHyperparamsParams(TypedDict, total=False):
    dataset_id: Required[str]
    """The dataset the hyperparameters are sized for.

    Must be a dataset you own that has finished processing.
    """

    model: str
    """Base model id from GET /autoscientist/models to tune for.

    Omit to size the recommendation against the model POST /autoscientist selects
    for this dataset; the resolved id is returned in the response `model` field.
    That pick assumes no `column_mapping`, so a create request supplying
    `column_mapping.reasoning_trace` can resolve a different model. Pass the
    returned `model` back on create to pin it.
    """

    augmentation_domain_rows: float
    """Number of synthetic domain-targeted rows you plan to generate.

    These are additional to your own rows and count toward the effective training
    size, so the recommendation matches what you will launch. Defaults to 0 (no
    augmentation).
    """

    augmentation_general_rows: float
    """Number of synthetic general-diversity rows you plan to generate.

    These are additional to your own rows and count toward the effective training
    size. Defaults to 0 (no augmentation).
    """
