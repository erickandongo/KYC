from pydantic import BaseModel, Field, field_validator
from datetime import datetime, date
from typing import Optional


class UserClaimBase(BaseModel):
    """Base schema for UserClaim with common fields"""
    submission_id: int = Field(..., description="Foreign key to kycsubmissions table")
    full_name: str = Field(..., min_length=1, max_length=255, description="User's full name")
    dob: date = Field(..., description="Date of birth")
    address: str = Field(..., min_length=1, max_length=255, description="User's address")
    id_number: str = Field(..., min_length=1, max_length=255, description="Government-issued ID number")
    nationality: str = Field(..., min_length=1, max_length=255, description="User's nationality")


class UserClaimCreate(UserClaimBase):
    """Schema for creating a new user claim"""
    pass


class UserClaimUpdate(BaseModel):
    """Schema for updating a user claim (all fields optional)"""
    submission_id: Optional[int] = None
    full_name: Optional[str] = Field(None, min_length=1, max_length=255)
    dob: Optional[date] = None
    address: Optional[str] = Field(None, min_length=1, max_length=255)
    id_number: Optional[str] = Field(None, min_length=1, max_length=255)
    nationality: Optional[str] = Field(None, min_length=1, max_length=255)


class UserClaimResponse(UserClaimBase):
    """Schema for user claim response (includes auto-generated fields)"""
    user_claim_id: int
    created_at: datetime

    @field_validator('dob', mode='before')
    @classmethod
    def convert_datetime_to_date(cls, v):
        """Convert datetime to date if needed (for database DateTime columns)"""
        if isinstance(v, datetime):
            return v.date()
        return v

    class Config:
        from_attributes = True


class UserClaimInDB(UserClaimResponse):
    """Schema for user claim stored in database"""
    pass
