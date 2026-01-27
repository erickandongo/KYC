from .client_routes import router as client_router
from .client_user_routes import router as client_user_router
from .kyc_submission_routes import router as kyc_submission_router
from .user_claim_routes import router as user_claim_router
from .verification_review_routes import router as verification_review_router
from .kyc_document_routes import router as kyc_document_router

__all__ = [
    "client_router",
    "client_user_router",
    "kyc_submission_router",
    "user_claim_router",
    "verification_review_router",
    "kyc_document_router",
]
