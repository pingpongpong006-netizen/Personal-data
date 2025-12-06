"""
Vector Store for RAG System

Stores and retrieves document embeddings using FAISS.
"""

import os
from typing import List, Optional
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings


def create_vector_store(chunks: List[Document], embedder: Embeddings, index_path: str = "rag/faiss_index") -> FAISS:
    """
    Create new FAISS vector store from documents
    
    Args:
        chunks: List of document chunks
        embedder: Embedding model
        index_path: Path to save index
        
    Returns:
        FAISS vector store
    """
    print(f"🔨 Creating FAISS vector store with {len(chunks)} chunks...")
    
    # Create FAISS index
    vectorstore = FAISS.from_documents(chunks, embedder)
    
    # Save to disk
    os.makedirs(os.path.dirname(index_path), exist_ok=True)
    vectorstore.save_local(index_path)
    
    print(f"✅ Vector store created and saved to: {index_path}")
    return vectorstore


def load_vector_store(embedder: Embeddings, index_path: str = "rag/faiss_index") -> Optional[FAISS]:
    """
    Load existing FAISS vector store from disk
    
    Args:
        embedder: Embedding model (must match the one used to create index)
        index_path: Path to saved index
        
    Returns:
        FAISS vector store or None if not found
    """
    if not os.path.exists(index_path):
        print(f"⚠️  No existing vector store found at: {index_path}")
        return None
    
    try:
        print(f"📂 Loading vector store from: {index_path}")
        vectorstore = FAISS.load_local(index_path, embedder, allow_dangerous_deserialization=True)
        print("✅ Vector store loaded successfully")
        return vectorstore
    except Exception as e:
        print(f"❌ Error loading vector store: {e}")
        return None


def create_or_load_vector_store(
    chunks: Optional[List[Document]], 
    embedder: Embeddings, 
    index_path: str = "rag/faiss_index",
    force_rebuild: bool = False
) -> Optional[FAISS]:
    """
    Load existing vector store or create new one if needed
    
    Args:
        chunks: Document chunks (required if creating new store)
        embedder: Embedding model
        index_path: Path to index
        force_rebuild: If True, rebuild index even if it exists
        
    Returns:
        FAISS vector store or None on error
    """
    # Try to load existing index
    if not force_rebuild:
        vectorstore = load_vector_store(embedder, index_path)
        if vectorstore is not None:
            return vectorstore
    
    # Create new index
    if chunks is None or len(chunks) == 0:
        print("❌ No chunks provided - cannot create vector store")
        return None
    
    return create_vector_store(chunks, embedder, index_path)


def add_documents_to_store(vectorstore: FAISS, chunks: List[Document], index_path: str = "rag/faiss_index") -> FAISS:
    """
    Add new documents to existing vector store
    
    Args:
        vectorstore: Existing FAISS vector store
        chunks: New document chunks to add
        index_path: Path to save updated index
        
    Returns:
        Updated FAISS vector store
    """
    print(f"➕ Adding {len(chunks)} new chunks to vector store...")
    
    vectorstore.add_documents(chunks)
    vectorstore.save_local(index_path)
    
    print("✅ Vector store updated")
    return vectorstore
