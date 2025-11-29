from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours
    
    # Google OAuth
    GOOGLE_CLIENT_ID: str
    GOOGLE_CLIENT_SECRET: str
    
    # Groq LLM 
    GROQ_API_KEY: str
    MODEL_NAME: str = "llama-3.3-70b-versatile"

    # Embedding model
    EMB_MODEL_NAME: str
    
    class Config:
      env_file = ".env"
      extra = "ignore"  # ignores extra fields in .env

@lru_cache()
def get_settings():
    return Settings()