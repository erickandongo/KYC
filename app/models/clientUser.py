from sqlalchemy import Column, Integer, DateTime, ForeignKey, Boolean
from datetime import datetime, timezone
from app.database import base
from sqlalchemy.orm import relationship

class ClientUser(base):
    __tablename__ = "client_users"

    clientUserId = Column(Integer, primary_key= True)
    client_id = Column(Integer, ForeignKey("clients.client_id"))  
    client_user_id_sent = Column(Integer)  
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    client = relationship("Client", back_populates="client_users")