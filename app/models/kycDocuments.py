from sqlalchemy import Column, String, Integer, DateTime, ForeignKey, Enum
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class KYCDocument(base):
    __tablename__ = "kycdocuments"

    document_id = Column(Integer, primary_key= True)
    submission_id = Column(Integer, ForeignKey("kycsubmissions.submission_id"))  
    document_type = Column(Enum("PDF", "IMAGE"), default="IMAGE", nullable=False)
    document_category = Column(Enum("front_id_card", "back_id_card", "selfie", name="document_category_enum"), nullable=True)
    file_path = Column(String(255), nullable=False)
    uploaded_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    submission = relationship("KYCSubmission", back_populates="documents")
