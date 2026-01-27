from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum, Boolean
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship



class KYCSubmission(base):
    __tablename__ = "kycsubmissions"

    submission_id = Column(Integer, primary_key= True)
    client_user_id_sent = Column(Integer)  
    status = Column(Enum("PENDING", "PROCESSING", "COMPLETED", "CANCELLED", name="submission_status"),
        default="PENDING", nullable=False)
    submit = Column(Boolean, default=False, nullable=False)
    reviewed_by = Column(Integer, nullable=True)
    review_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    documents = relationship("KYCDocument", back_populates="submission")
    user_claim = relationship("UserClaim", back_populates="submission", uselist=False)
    reviews = relationship("VerificationReview", back_populates="submission")
    
    # New relationship for automated verification results
    automation_result = relationship("AutomatedVerificationResult", uselist=False, back_populates="submission")
