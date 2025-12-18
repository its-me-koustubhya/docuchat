from pathlib import Path
from typing import List
import re
from pypdf import PdfReader
from docx import Document as DocxDocument
from langchain_text_splitters import RecursiveCharacterTextSplitter


def extract_text(file_path: str) -> str:
    """
    Extracts text from PDF, DOCX, or TXT file.
    
    Args:
        file_path: Path to the uploaded file
        
    Returns:
        Extracted text as string
        
    Raises:
        ValueError: If file type not supported or extraction fails
    """
    
    # Get file extension
    file_extension = Path(file_path).suffix.lower()
    
    # Extract based on file type
    if file_extension == ".pdf":
        return extract_from_pdf(file_path)
    elif file_extension == ".docx":
        return extract_from_docx(file_path)
    elif file_extension == ".txt":
        return extract_from_txt(file_path)
    else:
        raise ValueError(f"Unsupported file type: {file_extension}")


def extract_from_pdf(file_path: str) -> str:
    """Extract text from PDF using pypdf."""
    
    # Open PDF with PdfReader
    reader = PdfReader(file_path)
    
    # Extract text from each page
    text_parts = []
    for page in reader.pages:
        text = page.extract_text()
        if text.strip():  # Only add non-empty pages
            text_parts.append(text)
    
    # Join all pages with newlines
    return "\n\n".join(text_parts)


def extract_from_docx(file_path: str) -> str:
    """Extract text from DOCX using python-docx."""
    
    # Open document
    doc = DocxDocument(file_path)
    
    # Extract text from paragraphs
    text_parts = []
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            text_parts.append(paragraph.text)
    
    # Join paragraphs
    return "\n\n".join(text_parts)


def extract_from_txt(file_path: str) -> str:
    """Extract text from TXT file."""
    
    # Read file with UTF-8 encoding
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def clean_text(text: str) -> str:
    """
    Cleans extracted text.
    
    Operations:
    - Remove excessive whitespace
    - Normalize line breaks
    - Remove special characters (optional)
    """
    
    # Replace multiple spaces with single space
    text = re.sub(r' +', ' ', text)
    
    # Replace multiple newlines with double newline
    text = re.sub(r'\n\n+', '\n\n', text)
    
    # Strip leading/trailing whitespace
    return text.strip()
    

def chunk_text(text: str, chunk_size: int = 500, chunk_overlap: int = 50) -> List[str]:
    """
    Splits text into overlapping chunks.
    
    Args:
        text: The text to chunk
        chunk_size: Target chunk size in tokens (approximately)
        chunk_overlap: Number of overlapping tokens between chunks
        
    Returns:
        List of text chunks
    """
    
    # Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size * 4,  # Convert tokens to approx characters
        chunk_overlap=chunk_overlap * 4,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    # Split text
    chunks = text_splitter.split_text(text)
    
    # Filter out very short chunks
    chunks = [chunk for chunk in chunks if len(chunk.strip()) > 50]
    
    return chunks
    

def process_document(file_path: str) -> List[str]:
    """
    Complete pipeline: Extract → Clean → Chunk
    
    This is the main function called from routes.
    """

    # Extract text
    text = extract_text(file_path)
    
    # Validate extracted text
    if not text or len(text.strip()) < 100:
        raise ValueError("Document contains insufficient text")
    
    # Clean text
    text = clean_text(text)
    
    # Chunk text
    chunks = chunk_text(text)
    
    # Validate chunks
    if not chunks:
        raise ValueError("Failed to create chunks from document")
    
    return chunks
    
    