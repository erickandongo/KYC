from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class KYCDocument(base):
    __tablename__ = "kycdocuments"

    document_id = Column(Integer, primary_key= True)
    submission_id = Column(Integer, ForeignKey("clientkycsubmissions.submission_id"), nullable=False)  
    document_type = Column(Enum("PDF", "IMAGE"), default="IMAGE", nullable=False)
    file_path = Column(String(255), nullable=False)
    uploaded_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    submission = relationship("KYCSubmission", back_populates="documents")
