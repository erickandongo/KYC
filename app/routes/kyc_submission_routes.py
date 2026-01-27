from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.kycSubmission import KYCSubmissionCreate, KYCSubmissionResponse
from app.schemas.kycDocument import KYCDocumentResponse
    submit_kyc_submission
)
from app.services.automation_service import run_automation
class KYCSubmissionWithDocumentsResponse(KYCSubmissionResponse):
    """Response schema for KYC submission with documents"""
    documents: List[KYCDocumentResponse] = []


router = APIRouter(prefix="/kyc-submissions", tags=["kyc-submissions"])


@router.post("/", response_model=KYCSubmissionResponse, status_code=status.HTTP_201_CREATED)
async def create_kyc_submission_endpoint(submission: KYCSubmissionCreate, db: Session = Depends(get_db)):
    """Create a new KYC submission"""
    return create_kyc_submission(db, submission)


@router.patch("/{submission_id}/submit", response_model=KYCSubmissionResponse)
async def submit_kyc_submission_endpoint(
    submission_id: int, 
    background_tasks: BackgroundTasks, 
    db: Session = Depends(get_db)
):
    """Submit a KYC submission (set submit = True) and trigger automation"""
    submission = submit_kyc_submission(db, submission_id)
    if not submission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"KYC submission with ID {submission_id} not found"
        )
    
    # Trigger automation in background
    background_tasks.add_task(run_automation, submission.submission_id, db)
    
    return submission


@router.get("/{submission_id}", response_model=KYCSubmissionWithDocumentsResponse)
async def get_kyc_submission_endpoint(submission_id: int, db: Session = Depends(get_db)):
    """Get a KYC submission by ID with documents"""
    submission = get_kyc_submission_by_id(db, submission_id)
    if not submission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"KYC submission with ID {submission_id} not found"
        )
    
    # Convert to response model with documents
    response_data = KYCSubmissionWithDocumentsResponse.model_validate(submission)
    response_data.documents = [KYCDocumentResponse.model_validate(doc) for doc in submission.documents]
    return response_data


@router.get("/client-user/{client_user_id_sent}", response_model=List[KYCSubmissionWithDocumentsResponse])
async def get_kyc_submissions_by_client_user_endpoint(
    client_user_id_sent: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all KYC submissions for a specific client user"""
    submissions = get_kyc_submissions_by_client_user(db, client_user_id_sent, skip=skip, limit=limit)
    
    # Convert to response models with documents
    result = []
    for submission in submissions:
        response_data = KYCSubmissionWithDocumentsResponse.model_validate(submission)
        response_data.documents = [KYCDocumentResponse.model_validate(doc) for doc in submission.documents]
        result.append(response_data)
    
    return result
