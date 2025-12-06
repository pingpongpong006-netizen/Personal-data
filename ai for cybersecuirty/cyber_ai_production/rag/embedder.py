"""
Embedding Model for RAG System

Converts text into vector embeddings for semantic search.
"""

from langchain_community.embeddings import HuggingFaceEmbeddings
from typing import Optional


def get_embedder(model_name: str = "sentence-transformers/all-mpnet-base-v2") -> HuggingFaceEmbeddings:
    """
    Get embedding model for converting text to vectors
    
    Default model: all-mpnet-base-v2
    - Best overall quality for semantic search
    - 768-dimensional embeddings
    - Excellent for cybersecurity documentation
    
    Alternative models:
    - all-MiniLM-L6-v2: Faster, smaller (384-dim), good quality
    - multi-qa-mpnet-base-dot-v1: Optimized for Q&A
    
    Args:
        model_name: HuggingFace model identifier
        
    Returns:
        HuggingFaceEmbeddings instance
    """
    print(f"🧠 Loading embedding model: {model_name}")
    
    embeddings = HuggingFaceEmbeddings(
        model_name=model_name,
        model_kwargs={'device': 'cpu'},  # Use 'cuda' if GPU available
        encode_kwargs={'normalize_embeddings': True}  # Cosine similarity optimization
    )
    
    print("✅ Embedding model ready")
    return embeddings


def get_fast_embedder() -> HuggingFaceEmbeddings:
    """
    Get faster embedding model (lower quality, faster speed)
    
    Use for:
    - Large document collections (10,000+ docs)
    - Real-time applications
    - Resource-constrained environments
    
    Returns:
        HuggingFaceEmbeddings instance with fast model
    """
    return get_embedder("sentence-transformers/all-MiniLM-L6-v2")


def get_cybersecurity_embedder() -> HuggingFaceEmbeddings:
    """
    Get embedding model optimized for cybersecurity text
    
    Uses multi-qa model optimized for question-answering,
    which works well for CVE descriptions, threat intel, etc.
    
    Returns:
        HuggingFaceEmbeddings instance
    """
    return get_embedder("sentence-transformers/multi-qa-mpnet-base-dot-v1")
