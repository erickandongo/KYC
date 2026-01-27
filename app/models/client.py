from sqlalchemy import Column, String, Integer, DateTime, Boolean
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class Client(base):
    __tablename__ = "clients"

    client_id = Column(Integer, primary_key= True)
    name = Column(String(255), nullable= False, unique=True)
    api_key = Column(String(255), nullable= False, unique=True)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    client_users = relationship("ClientUser", back_populates="client")