from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.clientUser import ClientUserCreate, ClientUserUpdate, ClientUserResponse
from app.services import (
    create_client_user,
    get_client_user_by_id,
    get_client_users_by_client,
    delete_client_user
)
from app.services.client_service import get_client_by_id

router = APIRouter(prefix="/client-users", tags=["client-users"])


@router.post("/", response_model=ClientUserResponse, status_code=status.HTTP_201_CREATED)
async def create_client_user_endpoint(client_user: ClientUserCreate, db: Session = Depends(get_db)):
    """Create a new client user"""
    # Verify client exists
    client = get_client_by_id(db, client_user.client_id)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with ID {client_user.client_id} not found"
        )
    return create_client_user(db, client_user)


@router.get("/{client_user_id}", response_model=ClientUserResponse)
async def get_client_user_endpoint(client_user_id: int, db: Session = Depends(get_db)):
    """Get a client user by ID"""
    client_user = get_client_user_by_id(db, client_user_id)
    if not client_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client user with ID {client_user_id} not found"
        )
    return client_user


@router.get("/client/{client_id}", response_model=List[ClientUserResponse])
async def get_client_users_by_client_endpoint(
    client_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all client users for a specific client"""
    # Verify client exists
    client = get_client_by_id(db, client_id)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with ID {client_id} not found"
        )
    return get_client_users_by_client(db, client_id, skip=skip, limit=limit)


@router.delete("/{client_user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_client_user_endpoint(client_user_id: int, db: Session = Depends(get_db)):
    """Delete a client user (soft delete - set is_active = False)"""
    success = delete_client_user(db, client_user_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client user with ID {client_user_id} not found"
        )
    return None
