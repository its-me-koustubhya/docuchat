from google.oauth2 import id_token
from google.auth.transport import requests
import os

def verify_google_token(token: str) -> dict:
    """
    Verify Google ID token and return user info.
    
    Args:
        token: Google ID token from frontend
        
    Returns:
        dict with: email, name, sub (google_id), picture
    """
    try:
        # Verify the token
        client_id = os.getenv("GOOGLE_CLIENT_ID")
        idinfo = id_token.verify_oauth2_token(
            token, 
            requests.Request(), 
            client_id
        )
        
        # Token is valid, return user info
        return {
            "email": idinfo.get("email"),
            "name": idinfo.get("name"),
            "google_id": idinfo.get("sub"),
            "picture": idinfo.get("picture")
        }
        
    except ValueError as e:
        # Invalid token
        raise ValueError(f"Invalid Google token: {str(e)}")