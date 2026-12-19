# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from ..._models import BaseModel

__all__ = ["CombineValidateResponse", "Issue", "IssueColumn", "IssueColumnType", "IssueType"]


class IssueColumnType(BaseModel):
    dataset_id: str
    """Source Dataset ID."""

    type: str
    """DuckDB type observed for this Dataset."""


class IssueColumn(BaseModel):
    column: str
    """Column whose source types do not agree."""

    types: List[IssueColumnType]

    cast_to: str
    """Common DuckDB type used by the merge."""


class IssueType(BaseModel):
    dataset_id: str
    """Source Dataset ID."""

    training_type: Literal["instruction_dataset", "preference_pairs"]
    """Training type resolved for this source Dataset."""


class Issue(BaseModel):
    code: Literal[
        "too_few_sources",
        "too_many_sources",
        "duplicate_source_ids",
        "sources_too_large",
        "dataset_not_found",
        "wrong_organization",
        "dataset_not_ready",
        "missing_run_id",
        "mixed_multimodal_sources",
        "all_preference_sources_missing_dpo_columns",
        "incompatible_column_types",
        "preference_source_missing_ranked_generations",
        "mixed_training_types_resolved_to_sft",
    ]
    """Stable machine-readable validation issue code."""

    level: Literal["error", "warning"]
    """`error` blocks the merge; `warning` describes automatic reconciliation."""

    message: str
    """Preformed user-facing message."""

    count: Optional[float] = None

    limit: Optional[float] = None

    dataset_id: Optional[str] = None

    status: Optional[str] = None

    dataset_ids: Optional[List[str]] = None

    multimodal_dataset_ids: Optional[List[str]] = None

    text_dataset_ids: Optional[List[str]] = None

    columns: Optional[List[IssueColumn]] = None

    types: Optional[List[IssueType]] = None


class CombineValidateResponse(BaseModel):
    compatible: bool
    """Whether the proposed merge can proceed."""

    training_type: Optional[Literal["instruction_dataset", "preference_pairs"]] = None
    """Resolved training type for a compatible merge.

    Homogeneous source sets inherit their shared type; mixed instruction +
    preference sets resolve to `instruction_dataset`.
    """

    total_estimated_rows: Optional[float] = None
    """Sum of processed_rows across all sources for a compatible merge."""

    issues: List[Issue]
    """Validation diagnostics.

    Errors block the merge; warnings describe reconciliation the merge performs
    automatically.
    """
