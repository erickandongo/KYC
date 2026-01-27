from sqlalchemy.orm import Session
from app.models import ClientUser
from app.schemas.clientUser import ClientUserCreate, ClientUserUpdate
from typing import List, Optional


def create_client_user(db: Session, client_user: ClientUserCreate) -> ClientUser:
    """Create a new client user"""
    db_client_user = ClientUser(
        client_id=client_user.client_id,
        client_user_id_sent=client_user.client_user_id_sent,
        is_active=client_user.is_active if client_user.is_active is not None else True
    )
    db.add(db_client_user)
    db.commit()
    db.refresh(db_client_user)
    return db_client_user


def get_client_user_by_id(db: Session, client_user_id: int) -> Optional[ClientUser]:
    """Get a client user by ID"""
    return db.query(ClientUser).filter(ClientUser.clientUserId == client_user_id).first()


def get_client_users_by_client(db: Session, client_id: int, skip: int = 0, limit: int = 100) -> List[ClientUser]:
    """Get all client users for a specific client"""
    return db.query(ClientUser).filter(
        ClientUser.client_id == client_id
    ).offset(skip).limit(limit).all()


def delete_client_user(db: Session, client_user_id: int) -> bool:
    """Soft delete a client user (set is_active = False)"""
    db_client_user = get_client_user_by_id(db, client_user_id)
    if not db_client_user:
        return False
    
    db_client_user.is_active = False
    db.commit()
    return True
