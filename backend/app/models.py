from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    DateTime,
    ForeignKey,
    JSON,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Creator(Base):
    __tablename__ = "creators"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    platforms = Column(JSON, default=list)
    niche = Column(String)
    follower_count = Column(Integer)
    audience_demographics = Column(JSON, default=dict)
    sponsorship_rates = Column(JSON, default=dict)
    brand_preferences = Column(JSON, default=list)
    brand_exclusions = Column(JSON, default=list)

    emails = relationship("Email", back_populates="creator")


class Email(Base):
    __tablename__ = "emails"

    id = Column(Integer, primary_key=True, index=True)
    creator_id = Column(Integer, ForeignKey("creators.id"), nullable=True)

    thread_id = Column(String, index=True)
    sender_name = Column(String, nullable=False)
    sender_email = Column(String)
    brand_name = Column(String)
    subject = Column(String, nullable=False)
    body = Column(Text, nullable=False)
    received_at = Column(DateTime(timezone=True), server_default=func.now())

    is_read = Column(Boolean, default=False)
    is_archived = Column(Boolean, default=False)

    creator = relationship("Creator", back_populates="emails")
    analysis = relationship(
        "EmailAnalysis",
        back_populates="email",
        uselist=False,
        cascade="all, delete-orphan",
    )


class EmailAnalysis(Base):
    __tablename__ = "email_analyses"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"), unique=True)

    email_category = Column(String)
    opportunity_summary = Column(Text)
    proposed_budget = Column(String)
    deliverables = Column(JSON, default=list)
    platforms = Column(JSON, default=list)
    deadlines = Column(JSON, default=list)
    usage_rights = Column(Text)
    exclusivity_terms = Column(Text)
    payment_terms = Column(Text)
    missing_information = Column(JSON, default=list)

    creator_fit_score = Column(Integer)
    risk_level = Column(String)
    risk_reasons = Column(JSON, default=list)

    recommended_action = Column(Text)
    recommended_reply = Column(Text)

    model_name = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    email = relationship("Email", back_populates="analysis")


class ManagerFeedback(Base):
    __tablename__ = "manager_feedback"

    id = Column(Integer, primary_key=True, index=True)
    creator_id = Column(Integer, ForeignKey("creators.id"), nullable=False)

    thread_id = Column(String, index=True, nullable=True)
    sender_email = Column(String, nullable=True)
    subject = Column(String, nullable=False)

    action = Column(String, nullable=False)
    original_recommendation = Column(Text, nullable=True)
    final_reply = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())