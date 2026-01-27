from sqlalchemy.orm import Session
from app.models import UserClaim
from app.schemas.userClaim import UserClaimCreate, UserClaimUpdate
from typing import List, Optional
from datetime import datetime


def create_user_claim(db: Session, user_claim: UserClaimCreate) -> UserClaim:
    """Create a new user claim"""
    from datetime import date
    # Convert date to datetime for database storage
    dob_datetime = datetime.combine(user_claim.dob, datetime.min.time()) if isinstance(user_claim.dob, date) else user_claim.dob
    
    db_user_claim = UserClaim(
        submission_id=user_claim.submission_id,
        full_name=user_claim.full_name,
        dob=dob_datetime,
        address=user_claim.address,
        id_number=user_claim.id_number,
        nationality=user_claim.nationality
    )
    db.add(db_user_claim)
    db.commit()
    db.refresh(db_user_claim)
    return db_user_claim


def get_user_claim_by_id(db: Session, user_claim_id: int) -> Optional[UserClaim]:
    """Get a user claim by ID"""
    return db.query(UserClaim).filter(UserClaim.user_claim_id == user_claim_id).first()


def get_user_claims_by_client_user_id(db: Session, client_user_id_sent: int, skip: int = 0, limit: int = 100) -> List[UserClaim]:
    """Get all user claims for a specific client_user_id_sent"""
    from app.models import KYCSubmission
    return db.query(UserClaim).join(
        KYCSubmission, UserClaim.submission_id == KYCSubmission.submission_id
    ).filter(
        KYCSubmission.client_user_id_sent == client_user_id_sent
    ).offset(skip).limit(limit).all()
