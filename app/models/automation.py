from sqlalchemy import Column, Integer, String, ForeignKey, Float, Enum, JSON
from app.database import base
from sqlalchemy.orm import relationship

class AutomatedVerificationResult(base):
    __tablename__ = "automated_verification_results"
    
    id = Column(Integer, primary_key=True, index=True)
    submission_id = Column(Integer, ForeignKey("kycsubmissions.submission_id"))
    
    submission = relationship("KYCSubmission", back_populates="automation_result")
    
    # Matching Scores (0-100)
    face_match_score = Column(Float) # Euclidean distance (lower is better, < 0.6 is match)
    text_match_score = Column(Integer) # Average of name/dob/id scores
    
    # Detailed Breakdown
    details = Column(JSON) # { "name_score": 90, "dob_score": 100, ... }
    
    # Final Decision
    decision = Column(Enum("APPROVED", "REJECTED", "MANUAL_REVIEW", name="auto_decision_enum"))
    failure_reason = Column(String, nullable=True)
