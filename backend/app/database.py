"""
Creating a connection with our Database
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")

# Create engine - this connects to PostgreSQL
engine = create_engine(DATABASE_URL)

# SessionLocal - this creates database sessions for queries
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base - all models will inherit from this
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    """
    Creates a database session for each request.
    Automatically closes it when done.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()