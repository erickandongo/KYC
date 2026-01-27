from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from enum import Enum


class ReviewStatus(str, Enum):
    """Enum for review decision status"""
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"


class VerificationReviewBase(BaseModel):
    """Base schema for VerificationReview with common fields"""
    submission_id: int = Field(..., description="Foreign key to kycsubmissions table")
    decision: ReviewStatus = Field(default=ReviewStatus.PENDING, description="Review decision")
    comment: Optional[str] = Field(None, description="Reviewer's comment")


class VerificationReviewCreate(VerificationReviewBase):
    """Schema for creating a new verification review"""
    decision: Optional[ReviewStatus] = Field(default=ReviewStatus.PENDING)


class VerificationReviewUpdate(BaseModel):
    """Schema for updating a verification review"""
    submission_id: Optional[int] = None
    decision: Optional[ReviewStatus] = None
    comment: Optional[str] = None
    review_at: Optional[datetime] = None


class VerificationReviewResponse(VerificationReviewBase):
    """Schema for verification review response (includes auto-generated fields)"""
    review_id: int
    review_at: datetime

    class Config:
        from_attributes = True


class VerificationReviewInDB(VerificationReviewResponse):
    """Schema for verification review stored in database"""
    pass
