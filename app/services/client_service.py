from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models import Client
from app.schemas.client import ClientCreate, ClientUpdate
from typing import List, Optional


def create_client(db: Session, client: ClientCreate) -> Client:
    """Create a new client"""
    db_client = Client(
        name=client.name,
        api_key=client.api_key,
        is_active=client.is_active if client.is_active is not None else True
    )
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client


def get_client_by_id(db: Session, client_id: int) -> Optional[Client]:
    """Get a client by ID"""
    return db.query(Client).filter(Client.client_id == client_id).first()


def get_client_by_name(db: Session, name: str) -> Optional[Client]:
    """Get a client by name"""
    return db.query(Client).filter(Client.name == name).first()


def get_all_clients(db: Session, skip: int = 0, limit: int = 100) -> List[Client]:
    """Get all clients"""
    return db.query(Client).offset(skip).limit(limit).all()


def update_client(db: Session, client_id: int, client_update: ClientUpdate) -> Optional[Client]:
    """Update a client"""
    db_client = get_client_by_id(db, client_id)
    if not db_client:
        return None
    
    update_data = client_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_client, field, value)
    
    db.commit()
    db.refresh(db_client)
    return db_client


def delete_client(db: Session, client_id: int) -> bool:
    """Soft delete a client (set is_active = False)"""
    db_client = get_client_by_id(db, client_id)
    if not db_client:
        return False
    
    db_client.is_active = False
    db.commit()
    return True


def count_client_users(db: Session, client_id: int) -> int:
    """Count the number of client users for a client"""
    from app.models import ClientUser
    return db.query(func.count(ClientUser.clientUserId)).filter(
        ClientUser.client_id == client_id
    ).scalar()
