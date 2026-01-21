from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum, Text
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class VerificationReview(base):
    __table_name__ = "verification_reviews"

    review_id = Column(Integer, primary_key= True)
    submission_id = Column(Integer, ForeignKey("clientkycsubmissions.submission_id"), nullable=False) 
    decision = Column(Enum("PENDING", "PROCESSING", "COMPLETED", "CANCELLED", name="submission_status"),
        default="PENDING", nullable=False)
    comment = Column(Text)
    review_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    submission = relationship("KYCSubmission", back_populates="reviews")
