from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from .jwt_handler import verify_token
from ..database import get_db
from ..models import User
from uuid import UUID

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    """
    Extracts and verifies JWT token, returns authenticated user.
    """
  
    # Extract token from credentials.credentials
    token = credentials.credentials

    # Verify token (use verify_token function)
    payload = verify_token(token)

    # If None, raise HTTPException with 401 status
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
    # Extract user_id from payload
    user_id_uuid = UUID(payload["user_id"])

    # Query database for user
    user = db.query(User).filter(User.id == user_id_uuid).first()

    # If user not found, raise HTTPException with 401
    if not user:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    
    # Return user object
    return user