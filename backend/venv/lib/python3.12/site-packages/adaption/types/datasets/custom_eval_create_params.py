# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CustomEvalCreateParams"]


class CustomEvalCreateParams(TypedDict, total=False):
    judge_prompt: Required[str]
    """The judge rubric. Scored per sample against the original and adapted pairs."""

    name: str
    """Optional label so a history of rubrics stays legible."""
