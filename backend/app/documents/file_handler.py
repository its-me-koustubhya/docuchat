import os
import shutil
from pathlib import Path
from uuid import uuid4
from fastapi import UploadFile, HTTPException, status

# Configuration
BASE_DIR = Path(__file__).resolve().parent.parent.parent  # Goes up to project root
UPLOAD_DIR = BASE_DIR / "uploads"
ALLOWED_EXTENSIONS = {".pdf", ".txt", ".docx"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB in bytes

def validate_file(file: UploadFile) -> None:
    """
    Validates uploaded file.
    
    """
    # Step 1: Check file extension

    if Path(file.filename).suffix.lower() not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, "Invalid file type")
    
    # Step 2: Check file size
    
    file.file.seek(0, 2) 

    size = file.file.tell() 

    file.file.seek(0)

    if size > MAX_FILE_SIZE:
      raise HTTPException(400, "File too large")
    
    # Step 3: Check file has content
    if size == 0:
      raise HTTPException(400, "Empty file")
    


async def save_file(file: UploadFile, user_id: str) -> tuple[str, str]:
    """
    Saves uploaded file to disk.
    
    Returns:
        tuple: (file_path, document_id)
    
    """
    # Step 1: Validate file first
    validate_file(file)
    
    # Step 2: Create user directory
    user_dir = UPLOAD_DIR / user_id
    user_dir.mkdir(parents=True, exist_ok=True)
    
    # Step 3: Generate document ID and filename
    doc_id = str(uuid4())
    file_extension = Path(file.filename).suffix.lower()
    new_filename = f"{doc_id}{file_extension}"
    file_path = user_dir / new_filename
    
    # Step 4: Save file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Step 5: Return path and ID
    return (str(file_path), doc_id)


def delete_file(file_path: str) -> None:
    """
    Deletes file from disk.
    
    Used when:
    - User deletes document
    - Processing fails and needs cleanup
    """
    
    # Step 1: Check if file exists
    if Path(file_path).exists():
        Path(file_path).unlink()