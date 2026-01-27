from sqlalchemy.orm import Session
from app.models import KYCDocument
from app.schemas.kycDocument import KYCDocumentCreate, KYCDocumentUpdate
from typing import List, Optional


def create_kyc_document(db: Session, document: KYCDocumentCreate) -> KYCDocument:
    """Create a new KYC document"""
    db_document = KYCDocument(
        submission_id=document.submission_id,
        document_type=document.document_type,
        document_category=document.document_category,
        file_path=document.file_path
    )
    db.add(db_document)
    db.commit()
    db.refresh(db_document)
    return db_document


def get_kyc_document_by_id(db: Session, document_id: int) -> Optional[KYCDocument]:
    """Get a KYC document by ID"""
    return db.query(KYCDocument).filter(KYCDocument.document_id == document_id).first()


def get_documents_by_submission(db: Session, submission_id: int) -> List[KYCDocument]:
    """Get all documents for a specific submission"""
    return db.query(KYCDocument).filter(KYCDocument.submission_id == submission_id).all()
