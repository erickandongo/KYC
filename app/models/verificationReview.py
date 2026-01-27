from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum, Text
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class VerificationReview(base):
    __tablename__ = "verification_reviews"

    review_id = Column(Integer, primary_key= True)
    submission_id = Column(Integer, ForeignKey("kycsubmissions.submission_id"), nullable=False) 
    decision = Column(Enum("PENDING", "PROCESSING", "APPROVED", "REJECTED", name="review_status"),
        default="PENDING", nullable=False)
    comment = Column(Text)
    review_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    submission = relationship("KYCSubmission", back_populates="reviews")
