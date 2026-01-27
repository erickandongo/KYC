from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.verificationReview import VerificationReviewCreate, VerificationReviewResponse
from app.services import (
    create_verification_review,
    get_verification_review_by_id
)

router = APIRouter(prefix="/verification-reviews", tags=["verification-reviews"])


@router.post("/", response_model=VerificationReviewResponse, status_code=status.HTTP_201_CREATED)
async def create_verification_review_endpoint(review: VerificationReviewCreate, db: Session = Depends(get_db)):
    """Create a new manual verification review"""
    return create_verification_review(db, review)


@router.get("/{review_id}", response_model=VerificationReviewResponse)
async def get_verification_review_endpoint(review_id: int, db: Session = Depends(get_db)):
    """Get a verification review by ID"""
    review = get_verification_review_by_id(db, review_id)
    if not review:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Verification review with ID {review_id} not found"
        )
    return review
