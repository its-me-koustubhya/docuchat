from pydantic import BaseModel, EmailStr
from datetime import datetime
from uuid import UUID

class GoogleAuthRequest(BaseModel):
    """Data received from frontend after Google OAuth"""
    # email: str for development/testing purpose
    # name: str
    # google_id: str
    token: str # Now receives Google ID token


class UserResponse(BaseModel):
    """Data sent back to frontend"""
    id: UUID
    email: str
    name: str
    created_at: datetime
    
    class Config:
        from_attributes = True  # Allows SQLAlchemy models to be converted


class TokenResponse(BaseModel):
    """JWT token response"""
    access_token: str
    token_type: str = "bearer"
    user: UserResponse