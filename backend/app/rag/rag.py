from groq import Groq
import os
from typing import List, Dict
from .embeddings import search_similar_chunks

def build_prompt(chunks: List[Dict], question: str) -> str:
    """
    Build prompt with context and question.
    
    Args:
        chunks: List of relevant chunks from search
        question: User's question
        
    Returns:
        Formatted prompt string
    """
    # TODO: Implement prompt building
    
    # Build context from chunks
    context = "\n\n".join([
        f"[Source: {chunk['metadata']['filename']}, Chunk {chunk['metadata']['chunk_index']}]\n{chunk['text']}"
        for chunk in chunks
    ])
    
    # Build final prompt
    prompt = f"""Based on the following context from the user's documents, answer the question.
    If the answer is not in the context, say "I couldn't find information about this in your documents."
    
    Context:
    {context}
    
    Question: {question}
    
    Answer:"""
    
    return prompt
    
    

def generate_answer(question: str, user_id: str) -> Dict:
    """
    Main RAG function: Search → Build Prompt → Generate Answer
    
    Args:
        question: User's question
        user_id: Current user's ID
        document_id: Optional filter by specific document
        
    Returns:
        Dict with 'answer' and 'sources'
    """
    
    # Step 1: Search for relevant chunks
    chunks = search_similar_chunks(query=question, user_id=user_id, n_results=5)
    
    # Step 2: Check if we found anything
    if not chunks:
        return {
            'answer': "I couldn't find any relevant information in your documents.",
            'sources': [],
            'chunks_used': 0
        }
    
    # Step 3: Build prompt
    prompt = build_prompt(chunks, question)
    
    # Step 4: Call Groq API
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model=os.getenv("MODEL_NAME"),
        messages=[
            {"role": "system", "content": "You are a helpful assistant that answers questions based on the provided context."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,  # Lower temperature for more factual answers
        max_tokens=500
    )
    
    # Step 5: Extract answer
    answer = response.choices[0].message.content
    
    # Step 6: Format sources
    sources = [
        {
            'filename': chunk['metadata']['filename'],
            'chunk_index': chunk['metadata']['chunk_index'],
            'text': chunk['text'][:200] + "..."  # First 200 chars as preview
        }
        for chunk in chunks
    ]
    
    return {
        'answer': answer,
        'sources': sources,
        'chunks_used': len(chunks)
    }
    
    