from datetime import datetime
from typing import Optional, Literal

from pydantic import BaseModel, ConfigDict, Field


class AnalysisResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    email_category: Optional[str] = None
    opportunity_summary: Optional[str] = None
    proposed_budget: Optional[str] = None
    deliverables: list[str] = Field(default_factory=list)
    platforms: list[str] = Field(default_factory=list)
    deadlines: list[str] = Field(default_factory=list)
    usage_rights: Optional[str] = None
    exclusivity_terms: Optional[str] = None
    payment_terms: Optional[str] = None
    missing_information: list[str] = Field(default_factory=list)
    creator_fit_score: Optional[int] = None
    risk_level: Optional[str] = None
    risk_reasons: list[str] = Field(default_factory=list)
    recommended_action: Optional[str] = None
    recommended_reply: Optional[str] = None


class EmailResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    sender_name: str
    sender_email: Optional[str] = None
    brand_name: Optional[str] = None
    subject: str
    body: str
    is_read: bool
    is_archived: bool
    thread_id: Optional[str] = None
    received_at: Optional[datetime] = None
    analysis: Optional[AnalysisResponse] = None


class GmailAnalysisRequest(BaseModel):
    creator_id: int
    sender_name: str = "Unknown"
    sender_email: Optional[str] = None
    subject: str
    body: str


class FeedbackCreate(BaseModel):
    creator_id: int
    thread_id: Optional[str] = None
    sender_email: Optional[str] = None
    subject: str

    action: Literal["accepted", "edited", "rejected"]
    original_recommendation: Optional[str] = None
    final_reply: Optional[str] = None


class FeedbackResponse(BaseModel):
    id: int
    creator_id: int
    thread_id: Optional[str] = None
    sender_email: Optional[str] = None
    subject: str
    action: str
    original_recommendation: Optional[str] = None
    final_reply: Optional[str] = None
    created_at: Optional[datetime] = None

    model_config = ConfigDict(from_attributes=True)