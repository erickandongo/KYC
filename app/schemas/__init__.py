"""
Schemas module - Pydantic models for request/response validation

This module contains all Pydantic schemas that correspond to SQLAlchemy models.
Schemas are used for:
- Request validation (validating incoming data)
- Response serialization (formatting outgoing data)
- API documentation (automatic OpenAPI/Swagger docs)
"""

from .client import (
    ClientBase,
    ClientCreate,
    ClientUpdate,
    ClientResponse,
    ClientInDB
)

from .clientUser import (
    ClientUserBase,
    ClientUserCreate,
    ClientUserUpdate,
    ClientUserResponse,
    ClientUserInDB
)

from .kycSubmission import (
    KYCSubmissionBase,
    KYCSubmissionCreate,
    KYCSubmissionUpdate,
    KYCSubmissionResponse,
    KYCSubmissionInDB,
    SubmissionStatus
)

from .kycDocument import (
    KYCDocumentBase,
    KYCDocumentCreate,
    KYCDocumentUpdate,
    KYCDocumentResponse,
    KYCDocumentInDB,
    DocumentType
)

from .userClaim import (
    UserClaimBase,
    UserClaimCreate,
    UserClaimUpdate,
    UserClaimResponse,
    UserClaimInDB
)

from .verificationReview import (
    VerificationReviewBase,
    VerificationReviewCreate,
    VerificationReviewUpdate,
    VerificationReviewResponse,
    VerificationReviewInDB
)

__all__ = [
    # Client schemas
    "ClientBase",
    "ClientCreate",
    "ClientUpdate",
    "ClientResponse",
    "ClientInDB",
    # ClientUser schemas
    "ClientUserBase",
    "ClientUserCreate",
    "ClientUserUpdate",
    "ClientUserResponse",
    "ClientUserInDB",
    # KYCSubmission schemas
    "KYCSubmissionBase",
    "KYCSubmissionCreate",
    "KYCSubmissionUpdate",
    "KYCSubmissionResponse",
    "KYCSubmissionInDB",
    "SubmissionStatus",
    # KYCDocument schemas
    "KYCDocumentBase",
    "KYCDocumentCreate",
    "KYCDocumentUpdate",
    "KYCDocumentResponse",
    "KYCDocumentInDB",
    "DocumentType",
    # UserClaim schemas
    "UserClaimBase",
    "UserClaimCreate",
    "UserClaimUpdate",
    "UserClaimResponse",
    "UserClaimInDB",
    # VerificationReview schemas
    "VerificationReviewBase",
    "VerificationReviewCreate",
    "VerificationReviewUpdate",
    "VerificationReviewResponse",
    "VerificationReviewInDB",
]
