from pydantic import BaseModel
from typing import List, Optional

class ChatRequest(BaseModel):
    """Request from user asking a question"""
    question: str


class SourceInfo(BaseModel):
    """Information about a source chunk"""
    filename: str
    chunk_index: int
    text: str  # Excerpt from the chunk


class ChatResponse(BaseModel):
    """Response with AI answer and sources"""
    answer: str
    sources: List[SourceInfo]
    chunks_used: int