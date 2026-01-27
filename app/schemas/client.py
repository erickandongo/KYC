from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class ClientBase(BaseModel):
    """Base schema for Client with common fields"""
    name: str = Field(..., min_length=1, max_length=255, description="Client name")
    api_key: str = Field(..., min_length=1, max_length=255, description="API key for client authentication")
    is_active: bool = Field(default=True, description="Whether the client is active")


class ClientCreate(ClientBase):
    """Schema for creating a new client"""
    is_active: Optional[bool] = Field(default=True)


class ClientUpdate(BaseModel):
    """Schema for updating a client (all fields optional)"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    api_key: Optional[str] = Field(None, min_length=1, max_length=255)
    is_active: Optional[bool] = None


class ClientResponse(ClientBase):
    """Schema for client response (includes auto-generated fields)"""
    client_id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Allows conversion from SQLAlchemy models (Pydantic v2)


class ClientInDB(ClientResponse):
    """Schema for client stored in database (same as response for now)"""
    pass
