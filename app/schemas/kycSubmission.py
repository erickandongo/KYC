from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Literal
from enum import Enum


class SubmissionStatus(str, Enum):
    """Enum for submission status"""
    PENDING = "PENDING"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class KYCSubmissionBase(BaseModel):
    """Base schema for KYCSubmission with common fields"""
    client_user_id_sent: int = Field(..., description="Client user ID for this submission")
    status: SubmissionStatus = Field(default=SubmissionStatus.PENDING, description="Current status of submission")
    submit: bool = Field(default=False, description="Whether the submission has been submitted")


class KYCSubmissionCreate(KYCSubmissionBase):
    """Schema for creating a new KYC submission"""
    status: Optional[SubmissionStatus] = Field(default=SubmissionStatus.PENDING)
    submit: Optional[bool] = Field(default=False)


class KYCSubmissionUpdate(BaseModel):
    """Schema for updating a KYC submission"""
    client_user_id_sent: Optional[int] = None
    status: Optional[SubmissionStatus] = None
    submit: Optional[bool] = Field(None, description="Whether the submission has been submitted")
    reviewed_by: Optional[int] = Field(None, description="ID of reviewer")
    review_at: Optional[datetime] = None


class KYCSubmissionResponse(KYCSubmissionBase):
    """Schema for KYC submission response (includes auto-generated fields)"""
    submission_id: int
    submit: bool
    reviewed_by: Optional[int] = None
    review_at: datetime

    class Config:
        from_attributes = True


class KYCSubmissionInDB(KYCSubmissionResponse):
    """Schema for KYC submission stored in database"""
    pass
