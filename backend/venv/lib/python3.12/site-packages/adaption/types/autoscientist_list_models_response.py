# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["AutoscientistListModelsResponse", "Model"]


class Model(BaseModel):
    id: str
    """Identifier to pass as `model` when creating a job."""

    display_name: str
    """Human-readable model name."""

    api_model_size: Optional[str] = FieldInfo(alias="model_size", default=None)
    """Parameter count label (e.g. "8B", "70B")."""

    context_length: Optional[float] = None
    """Maximum context window in tokens."""

    methods: List[str]
    """Training methods supported (e.g. ["sft", "dpo"])."""

    training_types: List[str]
    """Training types supported (e.g. ["lora", "full"])."""

    train_with_reasoning: bool
    """Whether this model trains on reasoning traces.

    When false, mapping a `column_mapping.reasoning_trace` on this model is rejected
    rather than trained without the trace.
    """


class AutoscientistListModelsResponse(BaseModel):
    models: List[Model]
