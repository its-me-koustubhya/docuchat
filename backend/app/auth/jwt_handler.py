from datetime import datetime, timedelta, timezone
from jose import JWTError, jwt
from ..config import get_settings

settings = get_settings()

def create_access_token(data: dict):
    """
    Creates a JWT token.
    """
    to_encode = data.copy()
    expire_time = datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire_time})
    enc_jwt = jwt.encode(to_encode, key = settings.SECRET_KEY, algorithm= settings.ALGORITHM)

    return enc_jwt

def verify_token(token: str):
    """
    Verifies and decodes a JWT token.
    """
    try:
      deco_jwt = jwt.decode(token, key = settings.SECRET_KEY, algorithms= [settings.ALGORITHM])
      return deco_jwt
    
    except JWTError as e:
       print(f"Error occured while decoding jwt token: {e}")
       return None