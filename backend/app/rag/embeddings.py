from sentence_transformers import SentenceTransformer
import chromadb
from typing import List, Dict
from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize embedding model (load once, reuse everywhere)
_embedding_model = None

def get_embedding_model():
    """Lazy load embedding model (only loads when first used)"""
    global _embedding_model
    if _embedding_model is None:
        print("Loading embedding model...")
        _embedding_model = SentenceTransformer(os.getenv('EMB_MODEL_NAME'))
        print("Embedding model loaded!")
    return _embedding_model


# Initialize ChromaDB client
CHROMA_DB_DIR = Path(__file__).resolve().parent.parent.parent / "chroma_db"
CHROMA_DB_DIR.mkdir(exist_ok=True)

_chroma_client = None

def get_chroma_client():
    """Get or create ChromaDB client"""
    global _chroma_client
    if _chroma_client is None:
        _chroma_client = chromadb.PersistentClient(path=str(CHROMA_DB_DIR))
    return _chroma_client


def get_or_create_collection(collection_name: str = "documents"):
    """Get or create a ChromaDB collection"""
    client = get_chroma_client()
    try:
        collection = client.get_collection(name=collection_name)
    except:
        collection = client.create_collection(name=collection_name)
    return collection


def generate_embeddings(texts: List[str]) -> List[List[float]]:
    """
    Generate embeddings for a list of texts.
    
    Args:
        texts: List of text strings
        
    Returns:
        List of embeddings (each embedding is a list of 384 floats)
    """

    # Step 1: Get model
    model = get_embedding_model()
    
    # Step 2: Generate embeddings
    embeddings = model.encode(texts)
    
    # Step 3: Convert to list of lists (ChromaDB requires this format)
    return embeddings.tolist()
    

def store_embeddings(
    chunks: List[str],
    document_id: str,
    user_id: str,
    filename: str
) -> int:
    """
    Generate embeddings for chunks and store in ChromaDB.
    
    Args:
        chunks: List of text chunks
        document_id: UUID of the document
        user_id: UUID of the user
        filename: Original filename
        
    Returns:
        Number of chunks stored
    """
    
    # Step 1: Generate embeddings for all chunks
    embeddings = generate_embeddings(chunks)
    
    # Step 2: Get collection
    collection = get_or_create_collection()
    
    # Step 3: Prepare IDs and metadata
    ids = [f"{document_id}_chunk_{i}" for i in range(len(chunks))]
    metadatas = [
        {
            "document_id": document_id,
            "user_id": user_id,
            "filename": filename,
            "chunk_index": i
        }
        for i in range(len(chunks))
    ]
    
    # Step 4: Add to ChromaDB
    collection.add(
        documents=chunks,      # Original text
        embeddings=embeddings, # Vector representations
        ids=ids,              # Unique IDs
        metadatas=metadatas   # Additional info
    )
    
    return len(chunks)


def search_similar_chunks(
    query: str,
    user_id: str,
    n_results: int = 5
) -> List[Dict]:
    """
    Search for chunks similar to the query.
    
    Args:
        query: User's question
        user_id: Filter by this user's documents only
        n_results: Number of results to return
        
    Returns:
        List of dicts with 'text', 'metadata', 'distance'
    """
    
    # Step 1: Generate embedding for the query
    query_embedding = generate_embeddings([query])[0]
    
    # Step 2: Get collection
    collection = get_or_create_collection()
    
    # Step 3: Search ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        where={"user_id": user_id}  # ← CRITICAL: Only search user's docs!
    )
    
    # Step 4: Format results
    formatted_results = []
    for i in range(len(results['documents'][0])):
        formatted_results.append({
            'text': results['documents'][0][i],
            'metadata': results['metadatas'][0][i],
            'distance': results['distances'][0][i] if 'distances' in results else None
        })
    
    return formatted_results
    


def delete_document_embeddings(document_id: str):
    """
    Delete all embeddings for a document.
    Used when user deletes a document.
    """
    
    # Step 1: Get collection
    collection = get_or_create_collection()
    
    # Step 2: Get all IDs for this document
    results = collection.get(where={"document_id": document_id})
    
    # Step 3: Delete them
    if results['ids']:
        collection.delete(ids=results['ids'])
    