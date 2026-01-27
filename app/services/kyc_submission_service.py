from sqlalchemy.orm import Session, joinedload
from app.models import KYCSubmission, KYCDocument
from app.schemas.kycSubmission import KYCSubmissionCreate, KYCSubmissionUpdate
from typing import List, Optional


def create_kyc_submission(db: Session, submission: KYCSubmissionCreate) -> KYCSubmission:
    """Create a new KYC submission"""
    db_submission = KYCSubmission(
        client_user_id_sent=submission.client_user_id_sent,
        status=submission.status if submission.status else "PENDING",
        submit=submission.submit if submission.submit is not None else False
    )
    db.add(db_submission)
    db.commit()
    db.refresh(db_submission)
    return db_submission


def get_kyc_submission_by_id(db: Session, submission_id: int) -> Optional[KYCSubmission]:
    """Get a KYC submission by ID with documents"""
    return db.query(KYCSubmission).options(
        joinedload(KYCSubmission.documents)
    ).filter(KYCSubmission.submission_id == submission_id).first()


def get_kyc_submissions_by_client_user(db: Session, client_user_id_sent: int, skip: int = 0, limit: int = 100) -> List[KYCSubmission]:
    """Get all KYC submissions for a specific client user"""
    return db.query(KYCSubmission).options(
        joinedload(KYCSubmission.documents)
    ).filter(
        KYCSubmission.client_user_id_sent == client_user_id_sent
    ).offset(skip).limit(limit).all()


def submit_kyc_submission(db: Session, submission_id: int) -> Optional[KYCSubmission]:
    """Submit a KYC submission (set submit = True)"""
    db_submission = get_kyc_submission_by_id(db, submission_id)
    if not db_submission:
        return None
    
    db_submission.submit = True
    db.commit()
    db.refresh(db_submission)
    return db_submission
