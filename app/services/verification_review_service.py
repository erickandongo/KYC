from sqlalchemy.orm import Session
from app.models import VerificationReview
from app.schemas.verificationReview import VerificationReviewCreate, VerificationReviewUpdate
from typing import Optional


def create_verification_review(db: Session, review: VerificationReviewCreate) -> VerificationReview:
    """Create a new verification review"""
    db_review = VerificationReview(
        submission_id=review.submission_id,
        decision=review.decision if review.decision else "PENDING",
        comment=review.comment
    )
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def get_verification_review_by_id(db: Session, review_id: int) -> Optional[VerificationReview]:
    """Get a verification review by ID"""
    return db.query(VerificationReview).filter(VerificationReview.review_id == review_id).first()
