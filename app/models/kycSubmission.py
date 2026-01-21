from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship



class KYCSubmission(base):
    __tablename__ = "kycsubmissions"

    submission_id = Column(Integer, primary_key= True)
    client_user_id_sent = Column(Integer)  
    status = Column(Enum("PENDING", "PROCESSING", "COMPLETED", "CANCELLED", name="submission_status"),
        default="PENDING", nullable=False)
    reviewed_by = Column(Integer, nullable=True)
    review_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    document = relationship("KYCDocument", back_populates="submission")