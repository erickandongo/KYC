from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas.client import ClientCreate, ClientUpdate, ClientResponse
from app.services import (
    create_client,
    get_client_by_id,
    get_client_by_name,
    get_all_clients,
    update_client,
    delete_client,
    count_client_users
)

router = APIRouter(prefix="/clients", tags=["clients"])


@router.post("/", response_model=ClientResponse, status_code=status.HTTP_201_CREATED)
async def create_client_endpoint(client: ClientCreate, db: Session = Depends(get_db)):
    """Create a new client"""
    # Check if client with same name already exists
    existing = get_client_by_name(db, client.name)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Client with this name already exists"
        )
    return create_client(db, client)


@router.get("/", response_model=List[ClientResponse])
async def get_all_clients_endpoint(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Get all clients"""
    return get_all_clients(db, skip=skip, limit=limit)


@router.get("/name/{name}", response_model=ClientResponse)
async def get_client_by_name_endpoint(name: str, db: Session = Depends(get_db)):
    """Get a client by name"""
    client = get_client_by_name(db, name)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with name '{name}' not found"
        )
    return client


@router.get("/{client_id}", response_model=ClientResponse)
async def get_client_by_id_endpoint(client_id: int, db: Session = Depends(get_db)):
    """Get a client by ID"""
    client = get_client_by_id(db, client_id)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with ID {client_id} not found"
        )
    return client


@router.patch("/{client_id}", response_model=ClientResponse)
async def update_client_endpoint(client_id: int, client_update: ClientUpdate, db: Session = Depends(get_db)):
    """Update a client"""
    client = update_client(db, client_id, client_update)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with ID {client_id} not found"
        )
    return client


@router.delete("/{client_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_client_endpoint(client_id: int, db: Session = Depends(get_db)):
    """Delete a client (soft delete - set is_active = False)"""
    success = delete_client(db, client_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with ID {client_id} not found"
        )
    return None


@router.get("/{client_id}/users/count")
async def count_client_users_endpoint(client_id: int, db: Session = Depends(get_db)):
    """Count the number of client users for a client"""
    # Verify client exists
    client = get_client_by_id(db, client_id)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Client with ID {client_id} not found"
        )
    count = count_client_users(db, client_id)
    return {"client_id": client_id, "user_count": count}
