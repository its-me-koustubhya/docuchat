from sqlalchemy import Column, String, DateTime, null, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import datetime
import uuid
from .database import Base

class User(Base):
    __tablename__ = "users"  # Table name in PostgreSQL
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    email = Column(String(250), unique=True, nullable = False)
    google_id = Column(String(50), unique=True, nullable= False)

    name = Column(String(100), nullable= True)
    created_at = Column(DateTime(timezone=True) , default=lambda: datetime.datetime.now(datetime.timezone.utc))

    documents = relationship("Document", back_populates="users")

class Document(Base):
    __tablename__ = "documents"  # Table name in PostgreSQL
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable= False)

    filename = Column(String(250), nullable= False)
    file_path = Column(String(250), nullable= False)

    status = Column(String(50), default = 'processing')
    chunk_count = Column(Integer, default=0)
    uploaded_at = Column(DateTime(timezone=True), default=lambda: datetime.datetime.now(datetime.timezone.utc))

    users = relationship("User", back_populates="documents")