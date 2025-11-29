from typing import List
from pydantic import BaseModel
from datetime import datetime
from uuid import UUID

class DocumentResponse(BaseModel):
    """Response after uploading a document"""
    
    id: UUID
    filename: str
    status: str
    uploaded_at: datetime
    chunk_count: int
    
    class Config:
        from_attributes = True


class DocumentListResponse(BaseModel):
    """Response when listing all documents"""
    
    docs: List[DocumentResponse]