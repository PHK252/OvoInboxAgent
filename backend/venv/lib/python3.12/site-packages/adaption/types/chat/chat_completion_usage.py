# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["ChatCompletionUsage", "PromptTokensDetails", "CompletionTokensDetails"]


class PromptTokensDetails(BaseModel):
    cached_tokens: Optional[int] = None

    audio_tokens: Optional[int] = None


class CompletionTokensDetails(BaseModel):
    reasoning_tokens: Optional[int] = None

    audio_tokens: Optional[int] = None

    accepted_prediction_tokens: Optional[int] = None

    rejected_prediction_tokens: Optional[int] = None


class ChatCompletionUsage(BaseModel):
    prompt_tokens: int

    completion_tokens: int

    total_tokens: int

    prompt_tokens_details: Optional[PromptTokensDetails] = None

    completion_tokens_details: Optional[CompletionTokensDetails] = None
