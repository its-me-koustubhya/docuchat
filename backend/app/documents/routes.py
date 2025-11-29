from fastapi import APIRouter, Depends, UploadFile, File, HTTPException, status
from sqlalchemy.orm import Session
from pathlib import Path

from typing import List
from ..database import get_db
from ..models import User, Document
from ..auth.dependencies import get_current_user
from .doc_schemas import DocumentResponse
from ..rag.embeddings import delete_document_embeddings
from uuid import UUID
from .file_handler import save_file, delete_file
from .text_processor import process_document
from ..rag.embeddings import store_embeddings
from .chat_schemas import ChatRequest, ChatResponse
from ..rag.rag import generate_answer

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    file_path = None
    try:
        # Step 1: Check if user already has a file with this name
        existing_doc = db.query(Document).filter(
            Document.user_id == current_user.id,
            Document.filename == file.filename
        ).first()
        
        duplicate_warning = False
        if existing_doc:
            duplicate_warning = True
            print(f"⚠️ User already has a document named '{file.filename}'")
        
        # Step 2: Save file to disk (with unique doc_id, so no conflict)
        file_path, doc_id = await save_file(file, str(current_user.id))
        
        # Step 3: Process document
        chunks = process_document(file_path)

        # Step 4: Generate & store embeddings
        print(f"Generating embeddings for {len(chunks)} chunks...")
        chunks_stored = store_embeddings(
            chunks=chunks,
            document_id=doc_id,
            user_id=str(current_user.id),
            filename=file.filename
        )
        print(f"✅ Stored {chunks_stored} embeddings in ChromaDB")
        
        # Step 5: Create database record
        document = Document(
            id=doc_id,
            user_id=current_user.id,
            filename=file.filename,  
            file_path=file_path,
            status="ready",  
            chunk_count=len(chunks)  
        )
        db.add(document)
        db.commit()
        db.refresh(document)
        
        return document
        
    except ValueError as e:
        if file_path:
            delete_file(file_path)
        raise HTTPException(status_code=400, detail=str(e))
        
    except Exception as e:
        if file_path:
            delete_file(file_path)
        raise HTTPException(status_code=500, detail=f"Failed to process document: {str(e)}")
    
@router.get("/", response_model=List[DocumentResponse])
async def list_documents(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all documents for the current user.
    """
    documents = db.query(Document).filter(
        Document.user_id == current_user.id
    ).order_by(Document.uploaded_at.desc()).all()
    
    return documents
    
@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(
    document_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Delete a document and its embeddings.
    """
    # Find document
    document = db.query(Document).filter(
        Document.id == UUID(document_id),
        Document.user_id == current_user.id  # Security: only delete own docs
    ).first()
    
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    
    # Delete file from disk
    delete_file(document.file_path)
    
    # Delete embeddings from ChromaDB
    delete_document_embeddings(document_id)
    
    # Delete from database
    db.delete(document)
    db.commit()
    
    return None

@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    current_user: User = Depends(get_current_user)
):
    """
    Ask a question about your documents.
    
    This is the main RAG endpoint!
    """
    
    # Step 1: Generate answer using RAG
    result = generate_answer(
        question=request.question,
        user_id=str(current_user.id)
    )
    
    # Step 2: Return response
    return ChatResponse(
        answer=result['answer'],
        sources=result['sources'],
        chunks_used=result['chunks_used']
    )
    