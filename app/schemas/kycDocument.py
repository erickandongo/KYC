from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from enum import Enum


class DocumentType(str, Enum):
    """Enum for document types"""
    PDF = "PDF"
    IMAGE = "IMAGE"


class DocumentCategory(str, Enum):
    """Enum for document categories"""
    FRONT_ID = "front_id_card"
    BACK_ID = "back_id_card"
    SELFIE = "selfie"


class KYCDocumentBase(BaseModel):
    """Base schema for KYCDocument with common fields"""
    submission_id: int = Field(..., description="Foreign key to kycsubmissions table")
    document_type: DocumentType = Field(default=DocumentType.IMAGE, description="Type of document")
    document_category: DocumentCategory = Field(..., description="Category: front_id_card, back_id_card, or selfie")
    file_path: str = Field(..., min_length=1, max_length=255, description="Path to the document file")


class KYCDocumentCreate(KYCDocumentBase):
    """Schema for creating a new KYC document"""
    pass


class KYCDocumentUpdate(BaseModel):
    """Schema for updating a KYC document"""
    submission_id: Optional[int] = None
    document_type: Optional[DocumentType] = None
    file_path: Optional[str] = Field(None, min_length=1, max_length=255)


class KYCDocumentResponse(KYCDocumentBase):
    """Schema for KYC document response (includes auto-generated fields)"""
    document_id: int
    uploaded_at: datetime

    class Config:
        from_attributes = True


class KYCDocumentInDB(KYCDocumentResponse):
    """Schema for KYC document stored in database"""
    pass
