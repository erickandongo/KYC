from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class UserClaim(base):
    __tablename__= "user_claims"

    user_claim_id = Column(Integer, primary_key= True)
    submission_id = Column(Integer, ForeignKey("clientkycsubmissions.submission_id"), nullable=False)  
    full_name = Column(String(255), nullable=False)
    dob = Column(DateTime, nullable=False)
    address = Column(String(255), nullable=False)
    id_number = Column(String(255), nullable=False)
    nationality = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))


    submission = relationship("KYCSubmission", back_populates="user_claim")