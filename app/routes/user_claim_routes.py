from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.userClaim import UserClaimCreate, UserClaimResponse
from app.services import (
    create_user_claim,
    get_user_claim_by_id,
    get_user_claims_by_client_user_id
)

router = APIRouter(prefix="/user-claims", tags=["user-claims"])


@router.post("/", response_model=UserClaimResponse, status_code=status.HTTP_201_CREATED)
async def create_user_claim_endpoint(user_claim: UserClaimCreate, db: Session = Depends(get_db)):
    """Create a new user claim"""
    return create_user_claim(db, user_claim)


@router.get("/{user_claim_id}", response_model=UserClaimResponse)
async def get_user_claim_endpoint(user_claim_id: int, db: Session = Depends(get_db)):
    """Get a user claim by ID"""
    user_claim = get_user_claim_by_id(db, user_claim_id)
    if not user_claim:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User claim with ID {user_claim_id} not found"
        )
    return user_claim


@router.get("/client-user/{client_user_id_sent}", response_model=List[UserClaimResponse])
async def get_user_claims_by_client_user_endpoint(
    client_user_id_sent: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all user claims for a specific client_user_id_sent"""
    return get_user_claims_by_client_user_id(db, client_user_id_sent, skip=skip, limit=limit)
