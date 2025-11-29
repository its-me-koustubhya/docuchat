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
    
    # Step 1: Get file extension
    file_extension = Path(file_path).suffix.lower()
    
    # Step 2: Extract based on file type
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
    
    # Step 1: Open PDF with PdfReader
    reader = PdfReader(file_path)
    
    # Step 2: Extract text from each page
    text_parts = []
    for page in reader.pages:
        text = page.extract_text()
        if text.strip():  # Only add non-empty pages
            text_parts.append(text)
    
    # Step 3: Join all pages with newlines
    return "\n\n".join(text_parts)


def extract_from_docx(file_path: str) -> str:
    """Extract text from DOCX using python-docx."""
    
    # Step 1: Open document
    doc = DocxDocument(file_path)
    
    # Step 2: Extract text from paragraphs
    text_parts = []
    for paragraph in doc.paragraphs:
        if paragraph.text.strip():
            text_parts.append(paragraph.text)
    
    # Step 3: Join paragraphs
    return "\n\n".join(text_parts)


def extract_from_txt(file_path: str) -> str:
    """Extract text from TXT file."""
    
    # Step 1: Read file with UTF-8 encoding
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
    
    # Step 1: Replace multiple spaces with single space
    text = re.sub(r' +', ' ', text)
    
    # Step 2: Replace multiple newlines with double newline
    text = re.sub(r'\n\n+', '\n\n', text)
    
    # Step 3: Strip leading/trailing whitespace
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
    
    # Step 1: Create text splitter
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size * 4,  # Convert tokens to approx characters
        chunk_overlap=chunk_overlap * 4,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    # Step 2: Split text
    chunks = text_splitter.split_text(text)
    
    # Step 3: Filter out very short chunks
    chunks = [chunk for chunk in chunks if len(chunk.strip()) > 50]
    
    return chunks
    

def process_document(file_path: str) -> List[str]:
    """
    Complete pipeline: Extract → Clean → Chunk
    
    This is the main function called from routes.
    """

    # Step 1: Extract text
    text = extract_text(file_path)
    
    # Step 2: Validate extracted text
    if not text or len(text.strip()) < 100:
        raise ValueError("Document contains insufficient text")
    
    # Step 3: Clean text
    text = clean_text(text)
    
    # Step 4: Chunk text
    chunks = chunk_text(text)
    
    # Step 5: Validate chunks
    if not chunks:
        raise ValueError("Failed to create chunks from document")
    
    return chunks
    
    