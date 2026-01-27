from pydantic import BaseModel
from typing import Optional, Dict, Any, Literal

class AutomationResultBase(BaseModel):
    face_match_score: float
    text_match_score: int
    details: Dict[str, Any]
    decision: Literal["APPROVED", "REJECTED", "MANUAL_REVIEW"]
    failure_reason: Optional[str] = None

class AutomationResultResponse(AutomationResultBase):
    id: int
    submission_id: int

    class Config:
        from_attributes = True
