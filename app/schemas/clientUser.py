from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ClientUserBase(BaseModel):
    """Base schema for ClientUser with common fields"""
    client_id: int = Field(..., description="Foreign key to clients table")
    client_user_id_sent: int = Field(..., description="User ID sent by the client")
    is_active: bool = Field(default=True, description="Whether the client user is active")


class ClientUserCreate(ClientUserBase):
    """Schema for creating a new client user"""
    is_active: Optional[bool] = Field(default=True)


class ClientUserUpdate(BaseModel):
    """Schema for updating a client user (all fields optional)"""
    client_id: Optional[int] = None
    client_user_id_sent: Optional[int] = None
    is_active: Optional[bool] = None


class ClientUserResponse(ClientUserBase):
    """Schema for client user response (includes auto-generated fields)"""
    clientUserId: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class ClientUserInDB(ClientUserResponse):
    """Schema for client user stored in database"""
    pass
