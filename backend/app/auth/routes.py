from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import User
from .schemas import GoogleAuthRequest, TokenResponse, UserResponse
from .jwt_handler import create_access_token
from .dependencies import get_current_user
from .google_oauth import verify_google_token

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/google", response_model=TokenResponse)
def google_auth(auth_data: GoogleAuthRequest, db: Session = Depends(get_db)):
    """
    Google OAuth endpoint.
    Receives Google ID token, verifies it, creates/finds user.
    """
    try:
        # ✅ Step 1: Verify Google token and get user info
        google_user = verify_google_token(auth_data.token)
        
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid Google token: {str(e)}"
        )
    
    # Step 2: Check if user exists
    user = db.query(User).filter(
        (User.email == google_user["email"]) | 
        (User.google_id == google_user["google_id"])
    ).first()
    
    # Step 3: Create user if doesn't exist
    if not user:
        user = User(
            email=google_user["email"],
            google_id=google_user["google_id"],
            name=google_user["name"]
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    
    # Create JWT token (works for both new and existing users)
    access_token = create_access_token({
        "user_id": str(user.id),
        "email": user.email
    })
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=user
    )
    

@router.get("/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    """
    Get current authenticated user info.
    """
    return current_user


@router.post("/logout")
def logout(current_user: User = Depends(get_current_user)):
    """
    Logout endpoint.
    Just validates token is still valid.
    Frontend should delete the token.
    """
    return {"message": "Logged out successfully", "user": current_user.email}