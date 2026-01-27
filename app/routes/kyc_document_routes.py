from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
import shutil
import os
import time
from app.database import get_db
from app.schemas.kycDocument import KYCDocumentCreate, KYCDocumentResponse, DocumentType, DocumentCategory
from app.services import (
    create_kyc_document,
    get_kyc_document_by_id
)
from app.services.kyc_submission_service import get_kyc_submission_by_id

router = APIRouter(prefix="/kyc-documents", tags=["kyc-documents"])

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/", response_model=KYCDocumentResponse, status_code=status.HTTP_201_CREATED)
async def create_kyc_document_endpoint(
    submission_id: int = Form(...),
    file: UploadFile = File(...),
    document_type: DocumentType = Form(DocumentType.IMAGE),
    document_category: DocumentCategory = Form(...),
    db: Session = Depends(get_db)
):
    """Create a new KYC document with file upload"""
    # Verify submission exists
    submission = get_kyc_submission_by_id(db, submission_id)
    if not submission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"KYC submission with ID {submission_id} not found"
        )
    
    # Save file
    file_extension = os.path.splitext(file.filename)[1]
    timestamp = int(time.time())
    file_name = f"{submission_id}_{timestamp}{file_extension}"
    file_path = os.path.join(UPLOAD_DIR, file_name)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Create document record
    document_data = KYCDocumentCreate(
        submission_id=submission_id,
        document_type=document_type,
        document_category=document_category,
        file_path=file_path
    )
    
    return create_kyc_document(db, document_data)


@router.get("/{document_id}", response_model=KYCDocumentResponse)
async def get_kyc_document_endpoint(document_id: int, db: Session = Depends(get_db)):
    """Get a KYC document by ID"""
    document = get_kyc_document_by_id(db, document_id)
    if not document:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"KYC document with ID {document_id} not found"
        )
    return document
